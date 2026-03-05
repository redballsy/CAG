"""
CAG_PUR_MISTRAL.py
CAG 100% pur avec Mistral 7B - Un seul modèle, pas de fallback
Pour projet de recherche CAG vs RAG
"""

import ollama
import pandas as pd
import time
import re
import json
import psutil
import torch
import gc
from pathlib import Path
from datetime import datetime
from typing import List, Dict, Optional, Tuple


class CAGPurMistral:
    """
    CAG 100% PUR avec Mistral 7B
    - KV cache technique uniquement
    - Pas de fallback
    - Pas de cache sémantique
    - Pas de RAG
    - Un seul modèle : mistral:7b
    """
    
    def __init__(self, base_path: str):
        """
        Initialisation CAG pure avec Mistral 7B
        
        Args:
            base_path: Chemin vers le fichier Excel des codes
        """
        print("="*80)
        print("🚀 CAG PUR - Mistral 7B".center(80))
        print("="*80)
        
        # MODÈLE UNIQUE - Pas de fallback
        self.model = "mistral:7b"
        print(f"\n🤖 Modèle: {self.model}")
        
        # Configuration KV Cache
        self.num_ctx = 8192  # Contexte pour 436 codes
        self.temperature = 0.1
        self.num_predict = 10
        self.kv_cache_type = "q8_0"  # Quantification 8-bit pour économie VRAM
        
        print(f"⚙️  Configuration:")
        print(f"   • KV Cache: {self.kv_cache_type}")
        print(f"   • Contexte: {self.num_ctx} tokens")
        print(f"   • Température: {self.temperature}")
        
        # Vérifier mémoire
        self._check_memory()
        
        # Charger les codes
        self._load_codes(base_path)
        
        # Initialiser la session CAG (crée le KV cache)
        self._init_cag_session()
        
        # Métriques
        self.metrics = []
        self.session_id = datetime.now().strftime("%Y%m%d_%H%M%S")
        self.start_time = datetime.now()
        self.total_queries = 0
        self.successful_queries = 0
        self.total_time_ms = 0
        
        print("\n" + "="*80)
        print("✅ CAG PUR initialisé".center(80))
        print("="*80)
    
    def _check_memory(self):
        """Vérifie la mémoire disponible"""
        mem = psutil.virtual_memory()
        print(f"\n💾 RAM:")
        print(f"   • Totale: {mem.total/1024**3:.2f} GB")
        print(f"   • Disponible: {mem.available/1024**3:.2f} GB")
        print(f"   • Utilisée: {mem.used/1024**3:.2f} GB")
        
        # Mistral 7B nécessite environ 5GB
        if mem.available < 5 * 1024**3:
            print(f"⚠️  Attention: RAM faible pour Mistral 7B")
            print(f"   Minimum recommandé: 5 GB")
            print(f"   Disponible: {mem.available/1024**3:.2f} GB")
            
            # Suggestion d'activer le swap
            print(f"\n💡 Suggestion: Activez le swap Windows")
            print(f"   (voir instructions plus bas)")
    
    def _load_codes(self, base_path: str):
        """Charge les 436 codes CITP"""
        print(f"\n📚 Chargement des codes...")
        try:
            self.df = pd.read_excel(base_path)
            print(f"   • {len(self.df)} codes chargés")
            
            # Contexte avec TOUS les codes
            self.system_context = self._build_context()
            print(f"   • Taille contexte: {len(self.system_context)} caractères")
            print(f"   • Estimation tokens: ~2000")
            
        except Exception as e:
            print(f"❌ Erreur chargement: {e}")
            raise
    
    def _build_context(self) -> str:
        """Construit le contexte avec TOUS les codes"""
        context = """Tu es un expert en classification CITP (Classification Internationale Type des Professions).

Voici la liste COMPLÈTE des codes CITP. Tu dois les mémoriser parfaitement:

"""
        for _, row in self.df.iterrows():
            context += f"{row['code']}: {row['titre']}\n"
        
        context += """
RÈGLES STRICTES (à respecter IMPÉRATIVEMENT):
1. Réponds UNIQUEMENT avec le code à 4 chiffres
2. NE DONNE AUCUNE explication
3. Si tu ne trouves pas le code exact, réponds 0000
4. N'ajoute RIEN d'autre que le code

Exemples:
Question: Code pour Vendeurs à domicile ?
Réponse: 5243

Question: Quel est le code pour Infirmier ?
Réponse: 2221
"""
        return context
    
    def _init_cag_session(self):
        """
        Initialise la session CAG
        C'est ici que le KV cache est créé avec TOUS les codes
        """
        print(f"\n🔄 Initialisation du KV cache CAG...")
        
        # Message système avec TOUS les codes
        self.messages = [{
            "role": "system",
            "content": self.system_context
        }]
        
        try:
            # WARMUP - Force le calcul du KV cache
            # Les 436 codes sont chargés en VRAM
            start_time = time.time()
            
            print(f"   • Chargement de {len(self.df)} codes en mémoire...")
            
            response = ollama.chat(
                model=self.model,
                messages=self.messages + [{
                    "role": "user",
                    "content": "Confirme que tu as bien reçu et mémorisé tous les codes CITP."
                }],
                options={
                    "num_ctx": self.num_ctx,
                    "temperature": self.temperature,
                    "num_predict": self.num_predict,
                    "kv_cache_type": self.kv_cache_type,
                    "num_batch": 1,
                    "low_vram": False,
                    "f16_kv": False,
                    "use_mmap": True,
                    "use_mlock": True
                }
            )
            
            # Garder la réponse (pour l'historique, pas pour cache)
            self.messages.append({
                "role": "assistant",
                "content": response['message']['content']
            })
            
            warmup_time = time.time() - start_time
            print(f"   ✅ KV cache créé en {warmup_time:.2f}s")
            print(f"   • {len(self.df)} codes en mémoire")
            print(f"   • Type KV cache: {self.kv_cache_type}")
            print(f"   • Taille estimée: ~128 MB")
            
            self.kv_cache_loaded = True
            
        except Exception as e:
            print(f"❌ Erreur initialisation KV cache: {e}")
            print(f"   Vérifiez que:")
            print(f"   • Ollama est lancé (ollama serve)")
            print(f"   • Le modèle mistral:7b est installé (ollama pull mistral:7b)")
            print(f"   • Vous avez assez de mémoire (≥5GB)")
            raise
    
    def _estimate_kv_cache_size(self) -> float:
        """Estime la taille du KV cache"""
        # Pour 2000 tokens en q8_0: ~128 MB
        return 128.0
    
    def _extract_code(self, text: str) -> str:
        """Extrait le code à 4 chiffres de la réponse"""
        if not text:
            return "0000"
        
        # Chercher 4 chiffres consécutifs
        match = re.search(r'\b(\d{4})\b', text)
        if match:
            return match.group(1)
        
        # Chercher 3 chiffres (pour les codes comme 0110)
        match = re.search(r'\b(\d{3})\b', text)
        if match:
            return match.group(1)
        
        return "0000"
    
    def _force_gc(self):
        """Force le nettoyage mémoire"""
        gc.collect()
        if torch.cuda.is_available():
            torch.cuda.empty_cache()
    
    def classify(self, profession: str, index: Optional[int] = None) -> Dict:
        """
        Classification CAG pure - PAS DE FALLBACK
        
        Args:
            profession: La profession à classifier
            index: Index pour logging (optionnel)
        
        Returns:
            Dict avec résultats
        """
        start_time = time.time()
        
        result = {
            'profession': profession,
            'code': '0000',
            'latency_ms': 0,
            'success': False,
            'timestamp': datetime.now().isoformat()
        }
        
        try:
            # AJOUTER la question à l'historique
            self.messages.append({
                "role": "user",
                "content": f"Quel est le code CITP pour: {profession} ?"
            })
            
            # APPEL au modèle avec KV cache
            # Les 436 codes sont DÉJÀ en mémoire !
            response = ollama.chat(
                model=self.model,
                messages=self.messages,
                options={
                    "num_ctx": self.num_ctx,
                    "temperature": self.temperature,
                    "num_predict": self.num_predict,
                    "kv_cache_type": self.kv_cache_type
                }
            )
            
            # Extraire la réponse
            response_text = response['message']['content']
            code = self._extract_code(response_text)
            
            # Ajouter la réponse à l'historique
            self.messages.append({
                "role": "assistant",
                "content": response_text
            })
            
            # Mettre à jour le résultat
            result['code'] = code
            result['success'] = (code != "0000")
            
            # Mettre à jour les stats
            self.total_queries += 1
            if result['success']:
                self.successful_queries += 1
            
        except Exception as e:
            print(f"❌ Erreur classification: {e}")
            # PAS DE FALLBACK - On retourne 0000
            result['code'] = "0000"
            result['success'] = False
        
        finally:
            # Calculer le temps
            latency_ms = (time.time() - start_time) * 1000
            result['latency_ms'] = latency_ms
            self.total_time_ms += latency_ms
            
            # Logging
            if index:
                status = "✓" if result['success'] else "✗"
                print(f"[{index}] {status} {profession[:40]:<40} → {result['code']} ({latency_ms:.0f}ms)")
            
            # Sauvegarder la métrique
            self.metrics.append(result)
            
            # Nettoyage périodique (toutes les 20 requêtes)
            if len(self.metrics) % 20 == 0:
                self._force_gc()
                # Limiter l'historique pour éviter la dérive mémoire
                if len(self.messages) > 50:
                    self.messages = [self.messages[0]] + self.messages[-10:]
        
        return result
    
    def batch_classify(self, professions: List[str], batch_size: int = 5) -> List[Dict]:
        """
        Classification par lots
        
        Args:
            professions: Liste des professions
            batch_size: Taille des lots
        
        Returns:
            Liste des résultats
        """
        results = []
        total = len(professions)
        
        print(f"\n🚀 Début classification CAG pure: {total} professions")
        print(f"   Modèle: {self.model}")
        print(f"   KV Cache: {self.kv_cache_type}")
        print(f"   Batch size: {batch_size}")
        print("-" * 90)
        
        for i, profession in enumerate(professions):
            # Classifier
            result = self.classify(profession, i+1)
            results.append(result)
            
            # Pause périodique
            if (i+1) % batch_size == 0 and i+1 < total:
                print(f"   ⏸️ Pause de 2 secondes...")
                time.sleep(2)
            
            # Sauvegarde intermédiaire
            if (i+1) % 50 == 0:
                self._save_intermediate(results, i+1)
        
        return results
    
    def _save_intermediate(self, results: List[Dict], count: int):
        """Sauvegarde intermédiaire"""
        df = pd.DataFrame(results)
        filename = f"cag_intermediate_{self.session_id}_{count}.xlsx"
        df.to_excel(filename, index=False)
        print(f"\n💾 Sauvegarde intermédiaire: {filename}")
    
    def get_statistics(self) -> Dict:
        """Retourne les statistiques CAG"""
        if not self.metrics:
            return {}
        
        latencies = [m['latency_ms'] for m in self.metrics]
        
        return {
            'total_queries': len(self.metrics),
            'successful_queries': self.successful_queries,
            'success_rate': self.successful_queries / len(self.metrics) * 100,
            'avg_latency_ms': sum(latencies) / len(latencies),
            'min_latency_ms': min(latencies),
            'max_latency_ms': max(latencies),
            'median_latency_ms': sorted(latencies)[len(latencies)//2],
            'p95_latency_ms': sorted(latencies)[int(len(latencies)*0.95)],
            'total_time_seconds': sum(latencies) / 1000,
            'model': self.model,
            'kv_cache_type': self.kv_cache_type,
            'num_codes': len(self.df)
        }
    
    def print_report(self):
        """Affiche le rapport détaillé"""
        stats = self.get_statistics()
        
        print("\n" + "="*90)
        print("📊 RAPPORT CAG PUR - Mistral 7B".center(90))
        print("="*90)
        
        print(f"\n🔷 INFORMATIONS SESSION:")
        print(f"   • Session ID: {self.session_id}")
        print(f"   • Modèle: {stats['model']}")
        print(f"   • KV Cache: {stats['kv_cache_type']}")
        print(f"   • Codes chargés: {stats['num_codes']}")
        
        print(f"\n⚡ PERFORMANCES CAG PUR:")
        print(f"   • Total requêtes: {stats['total_queries']}")
        print(f"   • Taux de succès: {stats['success_rate']:.1f}%")
        print(f"   • Temps moyen: {stats['avg_latency_ms']:.1f} ms")
        print(f"   • Temps médian: {stats['median_latency_ms']:.1f} ms")
        print(f"   • P95: {stats['p95_latency_ms']:.1f} ms")
        print(f"   • Min: {stats['min_latency_ms']:.1f} ms")
        print(f"   • Max: {stats['max_latency_ms']:.1f} ms")
        print(f"   • Temps total: {stats['total_time_seconds']:.1f} secondes")
        
        print("\n" + "="*90)


# ============================================================================
# FONCTION PRINCIPALE
# ============================================================================

def main():
    """Point d'entrée principal"""
    
    # Configuration
    BASE_PATH = "data/codes_4_digits_complets.xlsx"
    INPUT_FILE = "C:/Users/Sy Savane Idriss/CAG/data/test.xlsx"
    OUTPUT_FILE = f"C:/Users/Sy Savane Idriss/CAG/data/resultats_cag_mistral_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
    
    # 1. Initialisation CAG pure avec Mistral
    print("\n" + "🚀"*45)
    print("🚀 CAG PUR - MISTRAL 7B".center(90))
    print("🚀 Pour comparaison CAG vs RAG".center(90))
    print("🚀"*45 + "\n")
    
    cag = CAGPurMistral(BASE_PATH)
    
    # 2. Charger les professions
    print(f"\n📖 Chargement du fichier test...")
    try:
        df_test = pd.read_excel(INPUT_FILE)
        professions = df_test['Libelle_CITP'].dropna().tolist()
        print(f"✅ {len(professions)} professions à classifier")
    except Exception as e:
        print(f"❌ Erreur: {e}")
        return
    
    # 3. Demander confirmation
    print(f"\n⚠️  {len(professions)} professions à classifier")
    print(f"   • Modèle: mistral:7b")
    print(f"   • KV Cache: q8_0")
    print(f"   • Temps estimé: ~{len(professions) * 0.5:.0f} secondes")
    print(f"   • PAS DE FALLBACK - CAG 100% pur")
    
    reponse = input("\n🚀 Démarrer la classification? (o/n): ")
    if reponse.lower() != 'o':
        print("Classification annulée.")
        return
    
    # 4. Classification
    results = cag.batch_classify(professions, batch_size=3)
    
    # 5. Sauvegarde
    df_results = pd.DataFrame(results)
    df_results.to_excel(OUTPUT_FILE, index=False)
    print(f"\n✅ Résultats sauvegardés: {OUTPUT_FILE}")
    
    # 6. Rapport
    cag.print_report()
    
    # 7. Sauvegarde des stats
    stats = cag.get_statistics()
    stats_file = f"cag_stats_{cag.session_id}.json"
    with open(stats_file, 'w', encoding='utf-8') as f:
        json.dump(stats, f, indent=2)
    print(f"\n📊 Statistiques exportées: {stats_file}")
    
    print("\n" + "✅"*45)
    print("✅ CAG PUR TERMINÉ".center(90))
    print("✅"*45 + "\n")


if __name__ == "__main__":
    main()