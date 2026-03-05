import pandas as pd
import numpy as np
from sentence_transformers import SentenceTransformer
import torch
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.feature_extraction.text import TfidfVectorizer
import matplotlib.pyplot as plt
import seaborn as sns
import os

# ============================================
# CONFIGURATION - À MODIFIER SI NÉCESSAIRE
# ============================================
FILE_PATH = r"C:\Users\Sy Savane Idriss\CAG\data\resultats_cag_pur_complet.xlsx"
THRESHOLD = 0.5  # Seuil de similarité (ajustable entre 0 et 1)
METHOD = 'semantic'  # 'semantic' ou 'tfidf'

# ============================================
# FONCTIONS
# ============================================

def load_data(file_path):
    """Charge les données depuis le fichier Excel"""
    print(f"📂 Chargement du fichier : {file_path}")
    
    if not os.path.exists(file_path):
        print(f"❌ Erreur : Le fichier {file_path} n'existe pas !")
        return None
    
    df = pd.read_excel(file_path)
    print(f"   ✅ {len(df)} lignes chargées")
    
    # Nettoyage
    df['metier_original'] = df['metier_original'].fillna('').astype(str)
    df['intitule_nace'] = df['intitule_nace'].fillna('').astype(str)
    
    return df

def calculate_similarity_semantic(df):
    """Calcule la similarité cosinus avec embeddings sémantiques"""
    print("\n🧠 Chargement du modèle sémantique (multilingue)...")
    model = SentenceTransformer('distiluse-base-multilingual-cased-v2')
    
    print("   Génération des embeddings (cela peut prendre 1-2 minutes)...")
    embeddings_metier = model.encode(
        df['metier_original'].tolist(), 
        convert_to_tensor=True,
        show_progress_bar=True
    )
    
    embeddings_nace = model.encode(
        df['intitule_nace'].tolist(), 
        convert_to_tensor=True,
        show_progress_bar=True
    )
    
    print("   Calcul des similarités...")
    similarities = torch.nn.functional.cosine_similarity(embeddings_metier, embeddings_nace)
    
    return similarities.cpu().numpy()

def calculate_similarity_tfidf(df):
    """Calcule la similarité cosinus avec TF-IDF (plus rapide)"""
    print("\n📊 Calcul des similarités avec TF-IDF...")
    
    vectorizer = TfidfVectorizer(
        analyzer='word',
        ngram_range=(1, 2),
        max_features=5000,
        stop_words='french'
    )
    
    # Fit sur tous les textes
    all_texts = pd.concat([df['metier_original'], df['intitule_nace']])
    vectorizer.fit(all_texts)
    
    # Transform
    metier_vec = vectorizer.transform(df['metier_original'])
    nace_vec = vectorizer.transform(df['intitule_nace'])
    
    # Calcul des similarités
    similarities = []
    for i in range(len(df)):
        sim = cosine_similarity(metier_vec[i], nace_vec[i])[0][0]
        similarities.append(sim)
    
    return np.array(similarities)

def calculate_success_rate(similarities, threshold):
    """Calcule le taux de réussite"""
    similarities = np.array(similarities)
    
    success_rate = np.mean(similarities >= threshold) * 100
    
    results = {
        'seuil': threshold,
        'taux_reussite': success_rate,
        'succes': np.sum(similarities >= threshold),
        'echecs': np.sum(similarities < threshold),
        'total': len(similarities),
        'moyenne': np.mean(similarities) * 100,
        'mediane': np.median(similarities) * 100,
        'min': np.min(similarities) * 100,
        'max': np.max(similarities) * 100,
        'ecart_type': np.std(similarities) * 100
    }
    
    return results

def display_results(results, similarities):
    """Affiche les résultats de manière lisible"""
    print("\n" + "="*60)
    print("📈 RÉSULTATS DE L'ANALYSE DE SIMILARITÉ")
    print("="*60)
    
    print(f"\n🎯 TAUX DE RÉUSSITE : {results['taux_reussite']:.2f}%")
    print(f"   (avec un seuil de similarité de {results['seuil']})")
    print(f"\n   ✓ Succès : {results['succes']} correspondances")
    print(f"   ✗ Échecs : {results['echecs']} correspondances")
    print(f"   📊 Total  : {results['total']} correspondances")
    
    print(f"\n📊 STATISTIQUES DE SIMILARITÉ :")
    print(f"   • Moyenne : {results['moyenne']:.2f}%")
    print(f"   • Médiane : {results['mediane']:.2f}%")
    print(f"   • Écart-type : {results['ecart_type']:.2f}%")
    print(f"   • Minimum : {results['min']:.2f}%")
    print(f"   • Maximum : {results['max']:.2f}%")

def show_examples(df, similarities, n_examples=10):
    """Montre des exemples de bonnes et mauvaises correspondances"""
    df_temp = df.copy()
    df_temp['similarite'] = similarities
    
    print("\n" + "="*60)
    print("🔍 EXEMPLES DE CORRESPONDANCES")
    print("="*60)
    
    # Meilleures correspondances
    print("\n✨ TOP 5 MEILLEURES CORRESPONDANCES :")
    top = df_temp.nlargest(5, 'similarite')[['metier_original', 'intitule_nace', 'similarite']]
    for idx, row in top.iterrows():
        print(f"\n   Similarité : {row['similarite']:.2%}")
        print(f"   Métier : {row['metier_original'][:60]}")
        print(f"   NACE   : {row['intitule_nace'][:60]}")
    
    # Pires correspondances
    print("\n⚠️ TOP 5 PIRE CORRESPONDANCES :")
    bottom = df_temp.nsmallest(5, 'similarite')[['metier_original', 'intitule_nace', 'similarite']]
    for idx, row in bottom.iterrows():
        print(f"\n   Similarité : {row['similarite']:.2%}")
        print(f"   Métier : {row['metier_original'][:60]}")
        print(f"   NACE   : {row['intitule_nace'][:60]}")

def plot_distribution(similarities, threshold):
    """Crée un graphique de distribution"""
    plt.figure(figsize=(15, 5))
    
    # Histogramme
    plt.subplot(1, 3, 1)
    plt.hist(similarities, bins=50, alpha=0.7, color='blue', edgecolor='black')
    plt.axvline(x=threshold, color='red', linestyle='--', linewidth=2, label=f'Seuil ({threshold})')
    plt.axvline(x=np.mean(similarities), color='green', linestyle='-', linewidth=2, label=f'Moyenne ({np.mean(similarities):.2f})')
    plt.xlabel('Score de similarité')
    plt.ylabel('Fréquence')
    plt.title('Distribution des similarités')
    plt.legend()
    plt.grid(True, alpha=0.3)
    
    # Boxplot
    plt.subplot(1, 3, 2)
    plt.boxplot(similarities, vert=False)
    plt.axvline(x=threshold, color='red', linestyle='--', linewidth=2, label=f'Seuil ({threshold})')
    plt.xlabel('Score de similarité')
    plt.title('Boxplot des similarités')
    plt.legend()
    plt.grid(True, alpha=0.3)
    
    # Camembert succès/échecs
    plt.subplot(1, 3, 3)
    succes = np.sum(similarities >= threshold)
    echecs = np.sum(similarities < threshold)
    plt.pie([succes, echecs], labels=[f'Succès\n({succes})', f'Échecs\n({echecs})'], 
            colors=['green', 'red'], autopct='%1.1f%%', startangle=90)
    plt.title('Proportion Succès / Échecs')
    
    plt.tight_layout()
    plt.savefig('resultats_similarite.png', dpi=300, bbox_inches='tight')
    plt.show()
    print("\n📊 Graphique sauvegardé : resultats_similarite.png")

def save_results(df, similarities, results, output_file='resultats_complets.xlsx'):
    """Sauvegarde les résultats dans un fichier Excel"""
    df_result = df.copy()
    df_result['similarite'] = similarities
    df_result['similarite_pourcentage'] = similarities * 100
    df_result['statut'] = np.where(similarities >= results['seuil'], 'SUCCÈS', 'ÉCHEC')
    
    # Réorganiser les colonnes
    cols = ['index', 'metier_original', 'code_nace', 'intitule_nace', 
            'similarite_pourcentage', 'statut', 'temps_execution']
    df_result = df_result[cols]
    df_result = df_result.sort_values('similarite_pourcentage', ascending=False)
    
    # Sauvegarde
    df_result.to_excel(output_file, index=False)
    print(f"\n💾 Résultats détaillés sauvegardés : {output_file}")
    
    return df_result

# ============================================
# EXÉCUTION PRINCIPALE
# ============================================

def main():
    print("="*60)
    print("🔬 ANALYSE DE SIMILARITÉ SÉMANTIQUE")
    print("="*60)
    
    # 1. Chargement
    df = load_data(FILE_PATH)
    if df is None:
        return
    
    # 2. Calcul des similarités
    if METHOD == 'semantic':
        similarities = calculate_similarity_semantic(df)
    else:
        similarities = calculate_similarity_tfidf(df)
    
    # 3. Calcul du taux de réussite
    results = calculate_success_rate(similarities, THRESHOLD)
    
    # 4. Affichage
    display_results(results, similarities)
    
    # 5. Exemples
    show_examples(df, similarities)
    
    # 6. Graphiques
    plot_distribution(similarities, THRESHOLD)
    
    # 7. Sauvegarde
    df_results = save_results(df, similarities, results)
    
    print("\n" + "="*60)
    print("✅ ANALYSE TERMINÉE")
    print("="*60)

# ============================================
# LANCEMENT DU SCRIPT
# ============================================
if __name__ == "__main__":
    main()