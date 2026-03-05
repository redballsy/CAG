import pandas as pd
import ollama
import re
from pathlib import Path

class CAGClassifierOptimise:
    def __init__(self, base_path, model_name="mistral"):
        self.model_name = model_name
        self.df = pd.read_excel(base_path)
        # Créer un dictionnaire de synonymes pour améliorer la recherche
        self.synonymes = {
            'vendeur': ['vendeur', 'vendre', 'vente', 'magasin', 'commerce', 'commerçant', 'étal', 'boutique'],
            'développeur': ['développeur', 'programmeur', 'logiciel', 'code', 'programmation', 'informatique'],
            'mécanicien': ['mécanicien', 'réparateur', 'garage', 'automobile', 'moteur', 'véhicule'],
            'infirmier': ['infirmier', 'infirmière', 'soignant', 'soins', 'hôpital', 'clinique'],
            'professeur': ['professeur', 'enseignant', 'instituteur', 'maître', 'éducation', 'école']
        }
        
    def _trouver_codes_pertinents(self, requete):
        """Trouve les codes les plus pertinents pour la requête"""
        requete_lower = requete.lower()
        mots = requete_lower.split()
        
        # Étendre les mots avec les synonymes
        mots_etendus = set(mots)
        for mot in mots:
            if mot in self.synonymes:
                mots_etendus.update(self.synonymes[mot])
        
        codes_pertinents = []
        
        for _, row in self.df.iterrows():
            titre = str(row['titre']).lower()
            score = 0
            
            # Compter les correspondances
            for mot in mots_etendus:
                if mot in titre:
                    score += 1
                    # Bonus si le mot est exactement le début du titre
                    if titre.startswith(mot):
                        score += 2
            
            if score > 0:
                row_dict = row.to_dict()
                row_dict['score'] = score
                codes_pertinents.append(row_dict)
        
        # Trier par score décroissant
        codes_pertinents = sorted(codes_pertinents, key=lambda x: x['score'], reverse=True)
        
        # Si pas de résultat, prendre un échantillon aléatoire
        if not codes_pertinents:
            codes_pertinents = self.df.sample(min(50, len(self.df))).to_dict('records')
        else:
            # Limiter aux 20 meilleurs
            codes_pertinents = codes_pertinents[:20]
        
        return pd.DataFrame(codes_pertinents)
    
    def classifier(self, requete):
        # Trouver les codes pertinents
        df_pertinents = self._trouver_codes_pertinents(requete)
        
        # Construire un petit contexte
        contexte = "Codes CITP pertinents (triés par pertinence):\n"
        for _, row in df_pertinents.iterrows():
            contexte += f"{row['code']}: {row['titre']}\n"
        
        prompt = f"""[INST] Choisis le code CITP qui correspond le mieux à: "{requete}"

{contexte}

RÈGLES:
1. Analyse attentivement la requête et les codes disponibles
2. Choisis le code le plus approprié
3. Réponds UNIQUEMENT avec le code à 4 chiffres

Code: [/INST]"""
        
        try:
            response = ollama.generate(
                model=self.model_name,
                prompt=prompt,
                options={"temperature": 0.1, "num_predict": 10}
            )
            
            # Extraire le code
            match = re.search(r'\b(\d{4})\b', response['response'])
            code = match.group(1) if match else "0000"
            
        except Exception as e:
            print(f"⚠️ Erreur Ollama: {e}")
            code = "0000"
        
        # Trouver le titre correspondant
        titre = self.df[self.df['code'].astype(str) == code]['titre'].values
        if len(titre) > 0:
            return code, titre[0]
        return code, "Intitulé non trouvé"
    
    def classifier_lot(self, fichier_requetes, colonne="Libelle_CITP"):
        """Classe toutes les requêtes d'un fichier Excel"""
        df_requetes = pd.read_excel(fichier_requetes)
        resultats = []
        
        print(f"\n📊 Traitement de {len(df_requetes)} requêtes...")
        
        for i, requete in enumerate(df_requetes[colonne]):
            print(f"   [{i+1}/{len(df_requetes)}] {requete[:30]}...")
            code, titre = self.classifier(requete)
            resultats.append({
                'requete': requete,
                'code_pred': code,
                'intitule_pred': titre
            })
        
        df_resultats = pd.DataFrame(resultats)
        return df_resultats


if __name__ == "__main__":
    BASE_PATH = "C:/Users/Sy Savane Idriss/CAG/data/codes_4_digits_complets.xlsx"
    
    print("="*60)
    print("🚀 CLASSIFICATION CAG OPTIMISÉE")
    print("="*60)
    
    cag = CAGClassifierOptimise(BASE_PATH)
    
    # Test unitaire
    tests = [
        "Développeur de logiciels",
        "Mécanicien automobile", 
        "Infirmier",
        "Vendeur en magasin",
        "Professeur des écoles",
        "Comptable",
        "Architecte",
        "Cuisinier"
    ]
    
    print("\n📋 TESTS UNITAIRES:")
    for test in tests:
        print(f"\n🔍 {test}")
        code, titre = cag.classifier(test)
        print(f"   → {code}: {titre}")
    
    # Classification complète (optionnel)
    reponse = input("\n❓ Voulez-vous classifier tout le fichier test.xlsx ? (o/n): ")
    if reponse.lower() == 'o':
        REQUETES_PATH = "C:/Users/Sy Savane Idriss/CAG/data/test.xlsx"
        SORTIE_PATH = "C:/Users/Sy Savane Idriss/CAG/data/resultats_complets.xlsx"
        
        df_resultats = cag.classifier_lot(REQUETES_PATH)
        df_resultats.to_excel(SORTIE_PATH, index=False)
        print(f"\n✅ Résultats sauvegardés dans: {SORTIE_PATH}")