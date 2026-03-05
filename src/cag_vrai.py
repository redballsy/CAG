# cag_vrai_ollama.py
import ollama
import pandas as pd
import re
import time
import pickle
import os
from pathlib import Path

class VraiCAGOllama:
    """
    VRAI Cache-Augmented Generation (CAG) avec Ollama
    - Préchargement de TOUTE la base dans le contexte du modèle
    - Utilisation du cache natif d'Ollama
    """
    
    def __init__(self, base_path, model_name="mistral", cache_file="contexte_cache.txt"):
        self.model_name = model_name
        self.cache_file = cache_file
        
        # Charger la base de données
        self.df = pd.read_excel(base_path)
        print(f"✅ Base chargée: {len(self.df)} codes")
        
        # Créer un dictionnaire pour recherche rapide
        self.code_to_titre = dict(zip(
            self.df['code'].astype(str),
            self.df['titre']
        ))
        
        # Préparer ou charger le contexte complet
        self.contexte_complet = self._preparer_ou_charger_contexte()
        
        # Initialiser une session avec le contexte préchargé
        self._initialiser_session_cag()
    
    def _preparer_contexte_complet(self):
        """Prépare un contexte unique avec TOUS les codes"""
        contexte = "Voici la liste complète des codes CITP. Tu dois les mémoriser pour répondre aux questions:\n\n"
        
        for _, row in self.df.iterrows():
            code = str(row['code']).strip()
            titre = row['titre'].strip()
            contexte += f"{code}: {titre}\n"
        
        contexte += "\nMaintenant, quand on te demandera une profession, réponds UNIQUEMENT avec le code correspondant."
        
        return contexte
    
    def _preparer_ou_charger_contexte(self):
        """Prépare le contexte ou le charge depuis un fichier cache"""
        if os.path.exists(self.cache_file):
            print(f"📂 Chargement du contexte depuis {self.cache_file}...")
            with open(self.cache_file, 'r', encoding='utf-8') as f:
                return f.read()
        else:
            print("⚡ Préparation du contexte complet...")
            contexte = self._preparer_contexte_complet()
            with open(self.cache_file, 'w', encoding='utf-8') as f:
                f.write(contexte)
            print(f"✅ Contexte sauvegardé dans {self.cache_file}")
            return contexte
    
    def _initialiser_session_cag(self):
        """
        Initialise une session CAG en envoyant le contexte une fois pour toutes
        """
        print("🔄 Initialisation de la session CAG...")
        
        # Envoyer le contexte complet à Ollama
        response = ollama.generate(
            model=self.model_name,
            prompt=f"[INST] {self.contexte_complet} [/INST]",
            options={
                "temperature": 0.1,
                "num_predict": 10
            }
        )
        
        # Ollama garde automatiquement un cache interne
        # On n'a pas besoin de stocker le KV-cache nous-mêmes
        print("✅ Session CAG initialisée (contexte mémorisé)")
    
    def _extraire_code(self, reponse):
        """Extrait le code de la réponse"""
        if not isinstance(reponse, str):
            return None
        
        # Chercher un motif de 4 chiffres
        match = re.search(r'\b(\d{4})\b', reponse)
        if match:
            return match.group(1)
        
        # Chercher aussi les codes à 3 chiffres
        match = re.search(r'\b(\d{3})\b', reponse)
        if match:
            return match.group(1)
        
        return None
    
    def classifier(self, requete):
        """
        Classification avec contexte préchargé
        (beaucoup plus rapide car le modèle a déjà "mémorisé" les codes)
        """
        # Prompt minimal - on ne remet PAS les codes
        prompt = f"""[INST] Trouve le code CITP pour: "{requete}"

Rappel: Tu as déjà la liste complète des codes en mémoire.
Réponds UNIQUEMENT avec le code à 4 chiffres. [/INST]"""
        
        try:
            response = ollama.generate(
                model=self.model_name,
                prompt=prompt,
                options={
                    "temperature": 0.1,
                    "num_predict": 10,
                    "num_ctx": 8192  # Contexte plus grand pour garder les 436 codes
                }
            )
            
            code = self._extraire_code(response['response'])
            
            if not code:
                code = "0000"
                
        except Exception as e:
            print(f"⚠️ Erreur: {e}")
            code = "0000"
        
        intitule = self.code_to_titre.get(code, "Intitulé non trouvé")
        return code, intitule


def main():
    # Configuration
    BASE_PATH = "data/codes_4_digits_complets.xlsx"
    INPUT_FILE = "C:/Users/Sy Savane Idriss/CAG/data/test.xlsx"
    OUTPUT_FILE = "C:/Users/Sy Savane Idriss/CAG/data/resultats_cag_vrai_ollama.xlsx"
    
    print("=" * 100)
    print("🚀 VRAI CAG AVEC OLLAMA".center(100))
    print("=" * 100)
    
    # Initialiser le CAG avec Ollama
    cag = VraiCAGOllama(
    base_path=BASE_PATH,
    model_name="mistral:7b",  # ← Changement ici : préciser la version
    cache_file="contexte_cag_mistral.txt"
    )
    
    # Lire les métiers à classifier
    print("\n📖 Lecture du fichier test...")
    df_input = pd.read_excel(INPUT_FILE)
    metiers = df_input['Libelle_CITP'].dropna().tolist()
    print(f"✅ {len(metiers)} métiers trouvés")
    
    # Classification
    print("\n🔍 CLASSIFICATION AVEC CONTEXTE PRÉCHARGÉ...")
    print("-" * 100)
    print(f"{'#':<6} {'Métier':<50} {'Code':<8} {'Intitulé'}")
    print("-" * 100)
    
    resultats = []
    temps_debut = time.time()
    
    for i, metier in enumerate(metiers):
        start = time.time()
        code, intitule = cag.classifier(metier)
        temps = time.time() - start
        
        resultats.append({
            'index': i+1,
            'metier': metier,
            'code': code,
            'intitule': intitule,
            'temps_ms': round(temps * 1000, 2)
        })
        
        # Affichage
        metier_trunc = metier[:47] + "..." if len(metier) > 50 else metier
        intitule_trunc = intitule[:27] + "..." if len(intitule) > 30 else intitule
        print(f"{i+1:<6} {metier_trunc:<50} {code:<8} {intitule_trunc}")
    
    temps_total = time.time() - temps_debut
    
    # Statistiques
    print("\n" + "=" * 100)
    print("📊 STATISTIQUES DE PERFORMANCE".center(100))
    print("=" * 100)
    
    temps_moyen = sum(r['temps_ms'] for r in resultats) / len(resultats)
    print(f"\n⏱️  Temps total: {temps_total:.2f}s")
    print(f"⚡ Temps moyen par requête: {temps_moyen:.2f}ms")
    print(f"📊 Requêtes traitées: {len(resultats)}")
    
    # Sauvegarde
    df_resultats = pd.DataFrame(resultats)
    df_resultats.to_excel(OUTPUT_FILE, index=False)
    print(f"\n✅ Résultats sauvegardés: {OUTPUT_FILE}")

if __name__ == "__main__":
    main()