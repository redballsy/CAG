# src/strategies/cag_mistral.py
import ollama
import pandas as pd
import re
import numpy as np
import json
from .base import BaseStrategy

class CAGMistralStrategy(BaseStrategy):
    """Stratégie CAG utilisant Mistral 7B via Ollama avec scores de confiance"""
    
    def __init__(self, model_name="mistral", nace_data_path=None, df_base=None):
        """
        Initialise la stratégie CAG avec Mistral
        
        Args:
            model_name: Nom du modèle Ollama (défaut: "mistral")
            nace_data_path: Chemin vers le fichier de données (optionnel)
            df_base: DataFrame déjà chargé (optionnel)
        """
        self.model_name = model_name
        
        # Charger les données
        if df_base is not None:
            self.df = df_base
        elif nace_data_path:
            self.df = pd.read_excel(nace_data_path) if nace_data_path.endswith('.xlsx') else pd.read_csv(nace_data_path)
        else:
            self.df = None
            print("⚠️ Aucune donnée fournie")
        
        if self.df is not None:
            print(f"✅ Base chargée: {len(self.df)} codes")
            
            # S'assurer que les colonnes ont les bons noms
            if 'code' not in self.df.columns:
                # Renommer la première colonne si nécessaire
                self.df = self.df.rename(columns={self.df.columns[0]: 'code'})
            if 'titre' not in self.df.columns:
                # Renommer la deuxième colonne si nécessaire
                self.df = self.df.rename(columns={self.df.columns[1]: 'titre'})
            
            self.context = self._prepare_context()
            print(f"📚 Contexte: {len(self.context)} caractères")
    
    def _prepare_context(self):
        """Prépare le contexte avec tous les codes NACE/CITP"""
        if self.df is None or len(self.df) == 0:
            return "Aucun code disponible."
        
        context = "Voici la liste des codes et leurs intitulés:\n\n"
        for _, row in self.df.iterrows():
            code = str(row['code']).strip()
            titre = str(row['titre']).strip()
            context += f"{code}: {titre}\n"
        
        return context
    
    def _construire_prompt_robuste(self, text):
        """
        Construit un prompt robuste avec règles strictes et exemples
        """
        # Limiter le contexte si trop long (pour Mistral)
        contexte_limite = self.context
        if len(self.context) > 8000:
            contexte_limite = self.context[:8000] + "\n... (contexte tronqué)"
        
        prompt = f"""[INST] Tu es un expert en classification des professions selon la nomenclature CITP (Classification Internationale Type des Professions).

RÈGLES STRICTES À RESPECTER ABSOLUMENT:
1. Tu dois répondre UNIQUEMENT avec le code à 4 chiffres
2. Ne donne AUCUNE explication, aucun texte supplémentaire
3. Ne mets pas de point, d'espace ou de commentaire après le code
4. Si tu hésites entre plusieurs codes, choisis le plus spécifique qui correspond le mieux
5. Si aucun code ne correspond parfaitement, choisis le plus proche

CONTEXTE - Tous les codes CITP disponibles:
{contexte_limite}

EXEMPLES DE CLASSIFICATION CORRECTE:
- Profession: "Développeur de logiciels" → Code: 2512
- Profession: "Mécanicien automobile" → Code: 7231
- Profession: "Infirmier" → Code: 2221
- Profession: "Vendeur en magasin" → Code: 5223
- Profession: "Professeur des écoles" → Code: 2341

TÂCHE À RÉALISER:
Trouve le code CITP qui correspond le mieux à la profession suivante:
"{text}"

RAPPEL: Ta réponse doit être UNIQUEMENT le code à 4 chiffres, rien d'autre.

Code: [/INST]"""
        
        return prompt
    
    def _construire_prompt_avec_confidence(self, text):
        """
        Construit un prompt qui demande un code avec un score de confiance
        """
        contexte_limite = self.context
        if len(self.context) > 8000:
            contexte_limite = self.context[:8000] + "\n... (contexte tronqué)"
        
        prompt = f"""[INST] Tu es un expert en classification des professions selon la nomenclature CITP.

Trouve le code CITP à 4 chiffres pour la profession suivante: "{text}"

Réponds UNIQUEMENT au format JSON suivant:
{{"code": "le_code_4_chiffres", "confidence": un_nombre_entre_0_et_1, "raison": "brève explication"}}

Le champ "confidence" doit refléter ta certitude:
- 1.0 = correspondance parfaite
- 0.8-0.9 = très bonne correspondance
- 0.6-0.7 = bonne correspondance
- 0.4-0.5 = correspondance approximative
- <0.4 = faible correspondance

CONTEXTE des codes disponibles:
{contexte_limite[:2000]}

Réponds UNIQUEMENT avec le JSON, rien d'autre. [/INST]"""
        
        return prompt
    
    def _extraire_code(self, reponse):
        """Extrait le code à 4 chiffres de la réponse avec validation"""
        reponse = reponse.strip()
        
        # Chercher un motif de 4 chiffres
        match = re.search(r'\b(\d{4})\b', reponse)
        if match:
            code = match.group(1)
            
            # Vérifier que le code existe dans la base
            if self.df is not None and code in self.df['code'].astype(str).values:
                return code
            else:
                print(f"⚠️ Code {code} trouvé mais n'existe pas dans la base")
                return None
        
        print(f"⚠️ Aucun code valide trouvé dans: '{reponse}'")
        return None
    
    def _extraire_code_avec_confidence(self, reponse):
        """
        Extrait le code et le score de confiance d'une réponse JSON
        
        Returns:
            (code, confidence, raison)
        """
        try:
            # Nettoyer la réponse pour extraire le JSON
            reponse = reponse.strip()
            
            # Chercher un JSON dans la réponse
            json_match = re.search(r'\{.*\}', reponse, re.DOTALL)
            if json_match:
                json_str = json_match.group()
                data = json.loads(json_str)
                
                code = str(data.get('code', '')).strip()
                confidence = float(data.get('confidence', 0.5))
                raison = data.get('raison', '')
                
                # Valider le code
                if re.match(r'^\d{4}$', code) and code in self.df['code'].astype(str).values:
                    return code, confidence, raison
            
            # Fallback: extraire le code normalement
            code = self._extraire_code(reponse)
            if code:
                return code, 0.7, "Code extrait sans score explicite"
            
        except Exception as e:
            print(f"⚠️ Erreur parsing JSON: {e}")
        
        return None, 0.0, "Erreur d'extraction"
    
    def encode_with_confidence(self, text, max_retries=2):
        """
        Encode un texte et retourne (code, confiance, description, raison)
        
        Args:
            text: Texte à classifier
            max_retries: Nombre maximum de tentatives
        
        Returns:
            (code, confiance_pourcentage, description, raison)
        """
        if self.df is None:
            return "0000", 0.0, "Base non chargée", "Erreur: base non chargée"
        
        for attempt in range(max_retries):
            try:
                # Utiliser le prompt avec JSON pour obtenir la confiance
                prompt = self._construire_prompt_avec_confidence(text)
                
                # Appeler Ollama
                response = ollama.generate(
                    model=self.model_name,
                    prompt=prompt,
                    options={
                        "temperature": 0.1,  # Bas pour être cohérent
                        "num_predict": 100,   # Suffisant pour le JSON
                    }
                )
                
                # Extraire code et confiance
                code, confidence, raison = self._extraire_code_avec_confidence(response['response'])
                
                if code:
                    # Obtenir la description
                    description = self.get_code_description(code)
                    
                    # Convertir en pourcentage
                    confidence_pct = round(confidence * 100, 2)
                    
                    return code, confidence_pct, description, raison
                
                # Si échec, essayer avec prompt simple
                if attempt == 0:
                    prompt_simple = self._construire_prompt_robuste(text)
                    response = ollama.generate(
                        model=self.model_name,
                        prompt=prompt_simple,
                        options={"temperature": 0.1, "num_predict": 10}
                    )
                    code = self._extraire_code(response['response'])
                    if code:
                        description = self.get_code_description(code)
                        # Calculer une confiance basée sur la longueur du code et sa présence
                        confidence_pct = self._calculer_confidence_fallback(code, text)
                        return code, confidence_pct, description, "Confiance estimée (fallback)"
                        
            except Exception as e:
                print(f"⚠️ Erreur tentative {attempt+1}: {e}")
        
        return "0000", 0.0, "Erreur de classification", f"Échec après {max_retries} tentatives"
    
    def _calculer_confidence_fallback(self, code, text):
        """
        Calcule une confiance approximative quand le modèle ne donne pas de score
        """
        confidence = 0.5  # Base
        
        # Facteur 1: Le code existe dans la base
        if code in self.df['code'].astype(str).values:
            confidence += 0.2
            
            # Facteur 2: Similarité avec la description
            description = self.get_code_description(code)
            mots_text = set(text.lower().split())
            mots_desc = set(description.lower().split())
            mots_communs = mots_text.intersection(mots_desc)
            
            if mots_communs:
                similarity = len(mots_communs) / max(len(mots_text), 1)
                confidence += similarity * 0.2
        
        # Facteur 3: Longueur du texte (plus long = plus spécifique)
        if len(text.split()) >= 3:
            confidence += 0.1
        
        return min(round(confidence * 100, 2), 100)
    
    def encode(self, text, max_retries=2):
        """
        Version simple qui ne retourne que le code
        """
        code, _, _, _ = self.encode_with_confidence(text, max_retries)
        return code
    
    def encode_batch_with_confidence(self, texts, show_progress=True):
        """
        Encode une liste de textes avec scores de confiance
        
        Returns:
            Liste de (code, confiance, description, raison)
        """
        results = []
        total = len(texts)
        
        for i, text in enumerate(texts):
            if show_progress:
                print(f"  [{i+1}/{total}] Traitement: {text[:40]}...")
            
            result = self.encode_with_confidence(text)
            results.append(result)
        
        return results
    
    def encode_batch(self, texts, show_progress=True):
        """
        Encode une liste de textes (version simple)
        """
        results = []
        for text in texts:
            results.append(self.encode(text))
        return results
    
    def get_code_description(self, code):
        """
        Retourne la description d'un code
        """
        if self.df is None:
            return "Base non chargée"
        
        code_str = str(code)
        row = self.df[self.df['code'].astype(str) == code_str]
        if not row.empty:
            return row.iloc[0]['titre']
        return "Code non trouvé"
    
    def get_top_k_predictions(self, text, k=3):
        """
        Retourne les k meilleures prédictions avec leurs scores
        """
        prompt = f"""[INST] Pour la profession "{text}", donne les {k} codes CITP les plus probables avec leurs scores de confiance.

Réponds au format JSON:
{{"predictions": [
    {{"code": "1234", "confidence": 0.9, "raison": "..."}},
    ...
]}} [/INST]"""
        
        try:
            response = ollama.generate(
                model=self.model_name,
                prompt=prompt,
                options={"temperature": 0.1, "num_predict": 200}
            )
            
            # Extraire le JSON
            json_match = re.search(r'\{.*\}', response['response'], re.DOTALL)
            if json_match:
                data = json.loads(json_match.group())
                predictions = data.get('predictions', [])
                
                results = []
                for pred in predictions:
                    code = pred.get('code', '')
                    conf = pred.get('confidence', 0) * 100
                    desc = self.get_code_description(code)
                    results.append((code, conf, desc))
                
                return results
                
        except Exception as e:
            print(f"⚠️ Erreur top_k: {e}")
        
        return []


# Exemple d'utilisation avec scores de confiance
if __name__ == "__main__":
    DATA_PATH = "C:/Users/Sy Savane Idriss/CAG/data/codes_4_digits_complets.xlsx"
    
    print("="*80)
    print("🧪 TEST CAG MISTRAL AVEC SCORES DE CONFIANCE")
    print("="*80)
    
    # Initialiser
    strategy = CAGMistralStrategy(
        model_name="mistral",
        nace_data_path=DATA_PATH
    )
    
    # Tester avec quelques professions
    tests = [
        "Développeur de logiciels",
        "Mécanicien automobile",
        "Infirmier",
        "Vendeur en magasin",
        "Professeur des écoles",
        "Conducteur de camion",
        "Agent d'entretien",
        "Comptable"
    ]
    
    print("\n📋 RÉSULTATS AVEC SCORES DE CONFIANCE:")
    print("-"*100)
    print(f"{'Profession':<30} {'Code':<8} {'Confiance':<10} {'Description'}")
    print("-"*100)
    
    for test in tests:
        code, conf, desc, raison = strategy.encode_with_confidence(test)
        print(f"{test[:28]:<30} {code:<8} {conf:>6.1f}%    {desc[:40]}")
        if conf < 50:
            print(f"  ⚠️ Raison: {raison}")
    
    print("\n" + "="*80)
    print("✅ Test terminé")