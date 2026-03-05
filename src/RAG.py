# cag_pur_complet.py
import pandas as pd
import ollama
import re
import time
from datetime import datetime
import os
import sys
from pathlib import Path

class CAGPur:
    """
    CAG (Cache-Augmented Generation) pur :
    - Le cache = la base de données (codes + titres)
    - Mistral utilise ce cache pour guider sa réponse
    """
    
    def __init__(self, base_path, model_name="mistral"):
        self.model_name = model_name
        self.df = pd.read_excel(base_path)
        print(f"✅ Base chargée (CACHE): {len(self.df)} codes")
        
        # Préparer le cache : dictionnaire {code: titre}
        self.cache = dict(zip(
            self.df['code'].astype(str), 
            self.df['titre']
        ))
        print(f"📚 Cache prêt: {len(self.cache)} entrées")
    
    def _rechercher_dans_cache(self, requete):
        """
        Recherche les codes pertinents dans le cache par mots-clés
        """
        mots_requete = set(requete.lower().split())
        scores = {}
        
        for code, titre in self.cache.items():
            titre_lower = titre.lower()
            score = 0
            
            for mot in mots_requete:
                if mot in titre_lower:
                    score += 1
            
            if score > 0:
                scores[code] = score
        
        # Trier par score
        codes_tries = sorted(scores.items(), key=lambda x: x[1], reverse=True)
        return [code for code, _ in codes_tries[:20]]  # Top 20
    
    def _construire_contexte_cache(self, requete):
        """
        Construit le contexte à partir du cache
        """
        codes_pertinents = self._rechercher_dans_cache(requete)
        
        contexte = "Codes CITP pertinents trouvés dans le cache:\n\n"
        for code in codes_pertinents[:15]:  # Limiter à 15 pour la taille
            contexte += f"{code}: {self.cache[code]}\n"
        
        return contexte, codes_pertinents
    
    def _extraire_code(self, reponse):
        """Extrait le code de la réponse"""
        if not isinstance(reponse, str):
            return None
        
        match = re.search(r'\b(\d{4})\b', reponse)
        if match:
            return match.group(1)
        
        match = re.search(r'\b(\d{3})\b', reponse)
        if match:
            return match.group(1)
        
        return None
    
    def classifier(self, requete):
        """
        Classification CAG pure :
        1. Recherche dans le cache
        2. Mistral utilise le cache pour décider
        """
        # Étape 1: Récupérer le contexte depuis le cache
        contexte_cache, codes_pertinents = self._construire_contexte_cache(requete)
        
        # Si aucun code pertinent, prendre les premiers de la base
        if not codes_pertinents:
            codes_pertinents = list(self.cache.keys())[:10]
            contexte_cache = "Codes disponibles (premiers de la base):\n"
            for code in codes_pertinents:
                contexte_cache += f"{code}: {self.cache[code]}\n"
        
        # Étape 2: Prompt avec le cache
        prompt = f"""[INST] En tant qu'expert en classification CITP, utilise le cache ci-dessous pour trouver le code correspondant à la profession.

Profession: "{requete}"

CACHE (codes disponibles):
{contexte_cache}

Instructions:
- Utilise UNIQUEMENT les codes du cache ci-dessus
- Choisis le code le plus approprié pour "{requete}"
- Réponds UNIQUEMENT avec le code à 4 chiffres

Code: [/INST]"""
        
        try:
            response = ollama.generate(
                model=self.model_name,
                prompt=prompt,
                options={"temperature": 0.1, "num_predict": 10}
            )
            
            code = self._extraire_code(response['response'])
            
            # Vérifier que le code est dans le cache
            if not code or code not in self.cache:
                code = codes_pertinents[0] if codes_pertinents else "0000"
                
        except Exception as e:
            print(f"⚠️ Erreur: {e}")
            code = codes_pertinents[0] if codes_pertinents else "0000"
        
        intitule = self.cache.get(code, "Intitulé non trouvé")
        return code, intitule


def main():
    # Configuration
    input_file = r"C:\Users\Sy Savane Idriss\CAG\data\test.xlsx"
    output_file = r"C:\Users\Sy Savane Idriss\CAG\data\resultats_cag_pur_complet.xlsx"
    rapport_file = output_file.replace('.xlsx', '_rapport.xlsx')

    print("=" * 100)
    print("🚀 CAG PUR - CLASSIFICATION DES 499 MÉTIERS".center(100))
    print("=" * 100)

    # Vérifier le fichier
    if not os.path.exists(input_file):
        print(f"❌ Fichier non trouvé: {input_file}")
        return

    print(f"📂 Fichier source: {input_file}")

    # Initialiser le CAG pur
    print("\n🔄 Initialisation du CAG pur...")
    cag = CAGPur(
        base_path="data/codes_4_digits_complets.xlsx",
        model_name="mistral"
    )

    # Lire le fichier
    print("📖 Lecture du fichier...")
    df = pd.read_excel(input_file)
    metiers = df['Libelle_CITP'].dropna().tolist()
    print(f"✅ {len(metiers)} métiers trouvés")

    # Statistiques
    print(f"\n📊 Statistiques:")
    print(f"   • Codes dans cache: {len(cag.cache)}")
    print(f"   • Métiers à classifier: {len(metiers)}")
    print(f"\n⏱️  Temps estimé: environ {len(metiers) * 1.2:.0f} secondes ({len(metiers) * 1.2 / 60:.1f} minutes)")

    # Démarrer
    input("Appuyez sur Entrée pour commencer la classification...")

    # Préparer les résultats
    resultats = []
    temps_debut = time.time()

    print("\n🔍 CLASSIFICATION EN COURS...")
    print("-" * 100)
    print(f"{'#':<6} {'Métier':<50} {'Code':<8} {'Intitulé'}")
    print("-" * 100)

    # Traiter TOUS les métiers
    for i, metier in enumerate(metiers):
        try:
            start_time = time.time()
            
            # Classifier
            code, intitule = cag.classifier(metier)
            
            temps = time.time() - start_time
            
            resultats.append({
                'index': i + 1,
                'metier_original': metier,
                'code_nace': code,
                'intitule_nace': intitule,
                'temps_execution': round(temps, 2)
            })
            
            # Afficher CHAQUE classification
            metier_trunc = metier[:47] + "..." if len(metier) > 50 else metier
            intitule_trunc = intitule[:27] + "..." if len(intitule) > 30 else intitule
            print(f"{i+1:<6} {metier_trunc:<50} {code:<8} {intitule_trunc}")
            
        except Exception as e:
            print(f"❌ Erreur ligne {i+1}: {metier[:30]}... - {str(e)}")
            resultats.append({
                'index': i + 1,
                'metier_original': metier,
                'code_nace': 'ERREUR',
                'intitule_nace': str(e),
                'temps_execution': 0
            })

    temps_total = time.time() - temps_debut

    print("\n" + "=" * 100)
    print("📊 RÉSULTATS FINAUX".center(100))
    print("=" * 100)

    # Créer le DataFrame final
    df_resultats = pd.DataFrame(resultats)

    # Statistiques
    nb_succes = len([r for r in resultats if r['code_nace'] != 'ERREUR'])
    nb_erreurs = len([r for r in resultats if r['code_nace'] == 'ERREUR'])
    taux_reussite = (nb_succes / len(resultats)) * 100 if resultats else 0
    temps_moyen = df_resultats[df_resultats['temps_execution'] > 0]['temps_execution'].mean()

    print(f"\n📈 Statistiques globales:")
    print(f"   • Total métiers: {len(resultats)}")
    print(f"   • Réussites: {nb_succes}")
    print(f"   • Erreurs: {nb_erreurs}")
    print(f"   • Taux de réussite: {taux_reussite:.1f}%")
    print(f"   • Temps total: {temps_total:.1f}s ({temps_total/60:.1f} minutes)")
    print(f"   • Temps moyen: {temps_moyen:.2f}s")

    # Sauvegarder les résultats
    print(f"\n💾 Sauvegarde des résultats...")
    df_resultats.to_excel(output_file, index=False)
    print(f"✅ Fichier sauvegardé: {output_file}")

    # Afficher les 10 premiers résultats
    print("\n📋 APERÇU DES 10 PREMIERS RÉSULTATS:")
    print("-" * 100)
    for i in range(min(10, len(df_resultats))):
        row = df_resultats.iloc[i]
        print(f"{i+1:<4} {row['metier_original'][:40]:40} → {row['code_nace']} - {row['intitule_nace'][:30]}")

    print("\n" + "=" * 100)
    print("🎉 CLASSIFICATION TERMINÉE!".center(100))
    print("=" * 100)
    print(f"\n📁 Résultats: {output_file}")
    print(f"⏱️  Durée totale: {temps_total/60:.1f} minutes")

if __name__ == "__main__":
    main()