# Ajouter en haut
from strategies.cag_mistral import CAGMistralStrategy

# Modifier la partie stratégies
strategies = {
    "mistral": CAGMistralStrategy,  # Votre nouvelle stratégie
    # "cag": CAGStrategy,  # À garder si vous voulez comparer
}

# Dans le parser, ajouter l'option
parser.add_argument("--strategy", choices=["mistral", "cag"], default="mistral")