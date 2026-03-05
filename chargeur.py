import pandas as pd
import ollama

class CAGClassifier:
    def __init__(self, base_de_donnees_path, model_name="mistral"):
        """
        Initialise le système CAG avec la base de données complète
        """
        self.model_name = model_name
        
        # Charger la base de données UNE SEULE FOIS
        self.df_base = pd.read_excel(base_de_donnees_path)
        
        # Construire le contexte unique avec TOUS les codes
        self.contexte = self._construire_contexte()
        
        print(f"✅ Base chargée: {len(self.df_base)} codes")
        print(f"📚 Contexte: {len(self.contexte)} caractères")
        
    def _construire_contexte(self):
        """
        Construit une chaîne de caractères contenant TOUS les codes
        Format optimisé pour Mistral
        """
        contexte = "BASE DE DONNÉES DES CODES NACE (CITP):\n\n"
        
        for _, row in self.df_base.iterrows():
            code = str(row['code']).strip()
            titre = str(row['titre']).strip()
            
            # Format clair et structuré
            contexte += f"CODE: {code} | INTITULÉ: {titre}\n"
            
        contexte += "\nUtilise UNIQUEMENT ces codes pour la classification."
        
        return contexte
    
    def _construire_prompt(self, requete):
        """
        Construit le prompt avec le contexte (base) + la requête
        """
        prompt = f"""[INST] Tu es un expert en classification des professions selon la nomenclature CITP.

{self.contexte}

TÂCHE: Trouve le code CITP qui correspond le mieux à la profession suivante:
"{requete}"

RÈGLES:
1. Analyse attentivement l'intitulé de la profession
2. Compare avec les codes disponibles dans la base
3. Choisis le code le plus pertinent
4. Réponds UNIQUEMENT avec le code (exemple: 2511)

Code CITP: [/INST]"""
        
        return prompt
    
    def classifier(self, requete):
        """
        Classe UNE requête en utilisant Mistral avec le contexte chargé
        """
        prompt = self._construire_prompt(requete)
        
        response = ollama.generate(
            model=self.model_name,
            prompt=prompt,
            options={
                "temperature": 0.1,    # Bas pour plus de précision
                "num_predict": 10,      # Limite la réponse au code
            }
        )
        
        code = response['response'].strip()
        return code
    
    def classifier_lot(self, fichier_requetes, colonne="Libelle_CITP"):
        """
        Classe toutes les requêtes d'un fichier Excel
        """
        # Charger les requêtes
        df_requetes = pd.read_excel(fichier_requetes)
        
        # Classifier chaque ligne
        codes = []
        for requete in df_requetes[colonne]:
            code = self.classifier(requete)
            codes.append(code)
            print(f"📝 '{requete[:30]}...' → {code}")
        
        # Ajouter les résultats
        df_requetes['code_predit'] = codes
        return df_requetes