import pandas as pd
import ollama
import re
from pathlib import Path
import sys
sys.path.append('C:/Users/Sy Savane Idriss/CAG')
from dictionnaire_contextuel_geant import DICT_FINAL

# Importer depuis test_cag_optimise
from src.test_cag_optimise import CAGClassifierOptimise

class CAGClassifierUltime(CAGClassifierOptimise):
    def __init__(self, base_path, model_name="mistral"):
        super().__init__(base_path, model_name)
        self.dict_contextuel = DICT_FINAL
        print(f"✅ Dictionnaire contextuel chargé: {len(self.dict_contextuel)} codes")
        
    def _trouver_codes_pertinents_ultime(self, requete):
        """Version avec dictionnaire contextuel"""
        requete_lower = requete.lower()
        # Normaliser la requête (enlever les accents pour la comparaison)
        requete_lower = requete_lower.replace('é', 'e').replace('è', 'e').replace('ê', 'e')
        requete_lower = requete_lower.replace('à', 'a').replace('â', 'a')
        requete_lower = requete_lower.replace('î', 'i').replace('ï', 'i')
        requete_lower = requete_lower.replace('ô', 'o').replace('ö', 'o')
        requete_lower = requete_lower.replace('ù', 'u').replace('û', 'u')
        
        mots_requete = set(requete_lower.split())
        scores = {}
        
        for code, data in self.dict_contextuel.items():
            if isinstance(data, dict) and 'mots' in data:
                # Normaliser aussi les mots du dictionnaire
                mots_contextuels = []
                for mot in data['mots']:
                    mot_norm = mot.lower().replace('é', 'e').replace('è', 'e').replace('ê', 'e')
                    mot_norm = mot_norm.replace('à', 'a').replace('â', 'a')
                    mot_norm = mot_norm.replace('î', 'i').replace('ï', 'i')
                    mot_norm = mot_norm.replace('ô', 'o').replace('ö', 'o')
                    mot_norm = mot_norm.replace('ù', 'u').replace('û', 'u')
                    mots_contextuels.append(mot_norm)
                
                tous_mots = set(mots_contextuels)
                score = 0
                
                for mot_requete in mots_requete:
                    for mot_contextuel in tous_mots:
                        if mot_requete == mot_contextuel:
                            score += 5
                        elif len(mot_requete) > 3 and mot_requete in mot_contextuel:
                            score += 2
                        elif len(mot_contextuel) > 3 and mot_contextuel in mot_requete:
                            score += 2
                
                if score > 0:
                    scores[code] = score
        
        codes_tries = sorted(scores.items(), key=lambda x: x[1], reverse=True)
        codes_pertinents = [code for code, _ in codes_tries[:20]]
        
        return codes_pertinents
    
    def classifier_ultime(self, requete):
        # Essayer d'abord avec le dictionnaire contextuel
        codes_pertinents = self._trouver_codes_pertinents_ultime(requete)
        
        # Si pas de résultat, utiliser la méthode parent
        if not codes_pertinents:
            df_pertinents = self._trouver_codes_pertinents(requete)
            codes_pertinents = df_pertinents['code'].astype(str).tolist() if not df_pertinents.empty else []
        
        if not codes_pertinents:
            return "0000", "Aucun code trouvé"
        
        df_pertinents = self.df[self.df['code'].astype(str).isin(codes_pertinents)]
        
        contexte = "Codes pertinents trouvés:\n"
        for _, row in df_pertinents.iterrows():
            contexte += f"{row['code']}: {row['titre']}\n"
        
        prompt = f"""[INST] Trouve le code CITP qui correspond exactement à: "{requete}"

{contexte}

Choisis le code le plus approprié et réponds UNIQUEMENT avec le code à 4 chiffres. [/INST]"""
        
        try:
            response = ollama.generate(
                model=self.model_name,
                prompt=prompt,
                options={"temperature": 0.1, "num_predict": 10}
            )
            match = re.search(r'\b(\d{4})\b', response['response'])
            code = match.group(1) if match else codes_pertinents[0]
        except Exception as e:
            print(f"⚠️ Erreur: {e}")
            code = codes_pertinents[0]
        
        titre = self.df[self.df['code'].astype(str) == code]['titre'].values
        if len(titre) > 0:
            return code, titre[0]
        return code, "Intitulé non trouvé"


if __name__ == "__main__":
    BASE_PATH = "C:/Users/Sy Savane Idriss/CAG/data/codes_4_digits_complets.xlsx"
    
    print("="*60)
    print("🚀 TEST CAG ULTIME")
    print("="*60)
    
    cag = CAGClassifierUltime(BASE_PATH)
    
    tests = [
        "Développeur de logiciels",
        "Mécanicien automobile",
        "Infirmier",
        "Vendeur en magasin",
        "Professeur des écoles"
    ]
    
    for test in tests:
        print(f"\n🔍 {test}")
        code, titre = cag.classifier_ultime(test)
        print(f"   → {code}: {titre}")