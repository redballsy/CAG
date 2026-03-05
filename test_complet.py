# test_complet.py
from src.dictionnaire_contextuel_geant import DICT_FINAL  # ← IMPORTANT: avec src.

print("="*60)
print("🧪 TEST DU DICTIONNAIRE CONTEXTUEL")
print("="*60)

print(f"\n✅ DICT_FINAL chargé: {len(DICT_FINAL)} codes")

# Test avec 7112
code_test = "7112"
if code_test in DICT_FINAL:
    data = DICT_FINAL[code_test]
    print(f"\n📌 Code {code_test}: {data['titre']}")
    print(f"   Description: {data['description'][:80]}...")
    print(f"   Mots-clés: {data['mots_cles'][:5]}...")