import ollama
from src.strategies.cag_mistral import CAGMistralStrategy

# Test simple d'Ollama
print("Test d'Ollama avec Mistral:")
response = ollama.generate(
    model='mistral',
    prompt='Dis "OK" en un mot'
)
print(f"Réponse: {response['response']}")

# Test de la stratégie
print("\nTest de la stratégie CAG:")
strategy = CAGMistralStrategy()
result = strategy.encode("Développement de logiciels sur mesure")
print(f"Classification: {result}")