# dictionnaire_contextuel_geant.py
# Cache CAG basé sur codes_4_digits_complets.xlsx
# Généré le 2024-03-02

DICT_FINAL = {
    # ============================================
    # CODES 1xxx - DIRECTEURS ET CADRES
    # ============================================
    
    "1111": {
        "titre": "Membres des corps législatifs",
        "description": "Membres des corps législatifs comme les députés et sénateurs qui votent les lois et siègent au parlement.",
        "mots_cles": [
            "député", "sénateur", "parlementaire", "élu", "législateur",
            "loi", "voter", "assemblée", "parlement", "commission",
            "circonscription", "hémicycle", "débattre", "légiférer"
        ],
        "mots_exclusifs": ["député", "sénateur", "parlementaire"],
        "synonymes": ["député", "sénateur", "parlementaire"],
        "variations": ["membre du parlement", "élu législatif"]
    },
    
    "1112": {
        "titre": "Cadres supérieurs de l'administration publique",
        "description": "Cadres supérieurs de l'administration publique comme les préfets et hauts fonctionnaires qui dirigent les services de l'État.",
        "mots_cles": [
            "préfet", "sous-préfet", "haut fonctionnaire", "administrateur civil",
            "ministère", "préfecture", "administration publique", "service public",
            "état", "collectivité", "diriger", "coordonner", "réglementer"
        ],
        "mots_exclusifs": ["préfet", "haut fonctionnaire"],
        "synonymes": ["haut fonctionnaire", "administrateur civil"],
        "variations": ["cadre de l'état", "directeur d'administration"]
    },
    
    "1113": {
        "titre": "Chefs traditionnels et chefs de village",
        "description": "Chefs traditionnels, rois, sultans et chefs de village qui gouvernent selon les coutumes locales.",
        "mots_cles": [
            "chef traditionnel", "chef de tribu", "chef de village", "roi",
            "reine", "sultan", "émir", "coutumier", "tribu", "village",
            "communauté", "coutume", "tradition", "arbitrer", "juger"
        ],
        "mots_exclusifs": ["chef traditionnel", "chef de tribu", "sultan"],
        "synonymes": ["chef coutumier", "roi", "sultan"],
        "variations": ["autorité traditionnelle", "chef de communauté"]
    },
    
    "1114": {
        "titre": "Dirigeants et cadres supérieurs d'organisations spécialisées",
        "description": "Dirigeants et cadres supérieurs d'organisations spécialisées comme les ONG, associations et syndicats.",
        "mots_cles": [
            "dirigeant associatif", "président ONG", "secrétaire général",
            "directeur fondation", "leader syndical", "coordinateur",
            "association", "organisation", "syndicat", "ONG", "fondation",
            "mobiliser", "représenter", "défendre", "sensibiliser"
        ],
        "mots_exclusifs": ["dirigeant associatif", "leader syndical"],
        "synonymes": ["directeur d'ONG", "secrétaire général"],
        "variations": ["responsable associatif", "dirigeant syndical"]
    },
    
    "1120": {
        "titre": "Directeurs généraux d'entreprise",
        "description": "Directeurs généraux d'entreprise (PDG, CEO) qui dirigent et stratégisent pour leur société.",
        "mots_cles": [
            "PDG", "directeur général", "CEO", "président-directeur général",
            "chief executive", "dirigeant entreprise", "patron",
            "stratégie", "vision", "décider", "piloter", "gouverner"
        ],
        "mots_exclusifs": ["PDG", "CEO", "président-directeur général"],
        "synonymes": ["PDG", "directeur général", "CEO"],
        "variations": ["chef d'entreprise", "dirigeant"]
    },
    
    "1211": {
        "titre": "Directeurs et cadres de direction, services financiers",
        "description": "Directeurs financiers qui gèrent les budgets, la trésorerie et les investissements d'une organisation.",
        "mots_cles": [
            "directeur financier", "CFO", "responsable finance", "trésorier",
            "contrôleur gestion", "directeur administratif", "finances",
            "budget", "comptabilité", "investissement", "trésorerie",
            "analyse financière", "prévision", "audit"
        ],
        "mots_exclusifs": ["directeur financier", "CFO", "trésorier"],
        "synonymes": ["CFO", "directeur financier"],
        "variations": ["responsable financier", "chief financial officer"]
    },
    
    "1212": {
        "titre": "Directeurs et cadres de direction, ressources humaines",
        "description": "Directeurs des ressources humaines qui gèrent le recrutement, la paie et le développement du personnel.",
        "mots_cles": [
            "DRH", "directeur RH", "responsable ressources humaines",
            "directeur du personnel", "recrutement", "formation", "paie",
            "administration personnel", "gestion carrière", "évaluation",
            "dialogue social", "syndicat"
        ],
        "mots_exclusifs": ["DRH", "directeur RH"],
        "synonymes": ["DRH", "directeur des ressources humaines"],
        "variations": ["responsable RH", "chief HR officer"]
    },
    
    "1213": {
        "titre": "Directeurs et cadres de direction, stratégie et planifications",
        "description": "Directeurs de la stratégie et planification qui définissent les objectifs et la feuille de route de l'entreprise.",
        "mots_cles": [
            "directeur stratégie", "chief strategy officer", "planificateur",
            "stratège", "directeur planification", "stratégie",
            "planification", "développement", "prospective", "vision",
            "objectifs", "feuille de route", "analyse stratégique"
        ],
        "mots_exclusifs": ["directeur stratégie", "chief strategy officer"],
        "synonymes": ["directeur de la stratégie", "CSO"],
        "variations": ["responsable planification", "stratège"]
    },
    
    "1219": {
        "titre": "Directeurs des services administratifs non classés ailleurs",
        "description": "Directeurs des services administratifs qui supervisent les fonctions support et l'intendance.",
        "mots_cles": [
            "directeur administratif", "responsable services généraux",
            "manager administration", "chef de service", "administration",
            "gestion", "organisation", "coordination", "support",
            "logistique interne", "services généraux", "intendance"
        ],
        "mots_exclusifs": ["directeur administratif", "services généraux"],
        "synonymes": ["directeur administratif"],
        "variations": ["responsable administration", "chef des services généraux"]
    },
    
    "1221": {
        "titre": "Directeurs et cadres de direction, ventes et commercialisation",
        "description": "Directeurs commerciaux et marketing qui gèrent les ventes, la prospection et la stratégie commerciale.",
        "mots_cles": [
            "directeur commercial", "chief sales officer", "responsable ventes",
            "directeur marketing", "commercial director", "vente",
            "commercial", "négociation", "prospection", "clientèle",
            "contrat", "chiffre affaires", "objectif commercial"
        ],
        "mots_exclusifs": ["directeur commercial", "chief sales officer"],
        "synonymes": ["directeur commercial", "CSO"],
        "variations": ["responsable des ventes", "directeur marketing"]
    },
    
    "1222": {
        "titre": "Directeurs et cadres de direction, publicité et relations publiques",
        "description": "Directeurs de la communication et des relations publiques qui gèrent l'image et la réputation de l'organisation.",
        "mots_cles": [
            "directeur communication", "chief communications officer",
            "responsable RP", "directeur relations publiques", "communication",
            "relations publiques", "publicité", "médias", "image",
            "réputation", "marque", "campagne", "événementiel"
        ],
        "mots_exclusifs": ["directeur communication", "chief communications officer"],
        "synonymes": ["directeur de la communication", "CCO"],
        "variations": ["responsable RP", "directeur des relations publiques"]
    },
    
    "1223": {
        "titre": "Directeurs et cadres de direction, recherche-développement",
        "description": "Directeurs de la recherche et développement qui pilotent l'innovation et les projets de R&D.",
        "mots_cles": [
            "directeur R&D", "chief technology officer", "directeur innovation",
            "responsable recherche", "directeur scientifique", "recherche",
            "développement", "innovation", "brevet", "expérimentation",
            "prototype", "laboratoire", "découverte"
        ],
        "mots_exclusifs": ["directeur R&D", "chief technology officer"],
        "synonymes": ["directeur de la recherche", "CTO"],
        "variations": ["responsable R&D", "directeur innovation"]
    },
    
    "1311": {
        "titre": "Directeurs et cadres de direction, agriculture et sylviculture",
        "description": "Directeurs agricoles qui gèrent les exploitations agricoles, les cultures et la production.",
        "mots_cles": [
            "directeur agricole", "directeur exploitation agricole",
            "directeur ferme", "agriculture", "sylviculture", "forêt",
            "culture", "ferme", "récolte", "champ", "plantation"
        ],
        "mots_exclusifs": ["directeur agricole", "directeur exploitation agricole"],
        "synonymes": ["directeur d'exploitation agricole"],
        "variations": ["responsable agricole", "chef d'exploitation"]
    },
    
    "1312": {
        "titre": "Directeurs et cadres de direction, aquaculture et pêche",
        "description": "Directeurs de l'aquaculture et de la pêche qui supervisent les élevages aquatiques et la production halieutique.",
        "mots_cles": [
            "directeur aquaculture", "directeur pêche", "aquaculture",
            "pêche", "pisciculture", "poisson", "élevage marin", "conchyliculture"
        ],
        "mots_exclusifs": ["directeur aquaculture", "directeur pêche"],
        "synonymes": ["directeur de la pêche"],
        "variations": ["responsable aquaculture"]
    },
    
    "1321": {
        "titre": "Directeurs et cadres de direction, industrie manufacturière",
        "description": "Directeurs de l'industrie manufacturière qui gèrent les usines et les lignes de production.",
        "mots_cles": [
            "directeur industriel", "directeur production", "industrie",
            "manufacture", "usine", "fabrication", "production", "atelier"
        ],
        "mots_exclusifs": ["directeur industriel", "directeur production"],
        "synonymes": ["directeur d'usine", "directeur de production"],
        "variations": ["responsable industriel", "chef de production"]
    },
    
    "1322": {
        "titre": "Directeurs et cadres de direction, mines",
        "description": "Directeurs des mines qui supervisent l'extraction et l'exploitation des ressources minières.",
        "mots_cles": [
            "directeur minier", "directeur mines", "mine", "minerai",
            "carrière", "extraction", "exploitation minière", "charbon"
        ],
        "mots_exclusifs": ["directeur minier", "directeur mines"],
        "synonymes": ["directeur de mine"],
        "variations": ["responsable minier", "chef de mine"]
    },
    
    "1323": {
        "titre": "Directeurs et cadres de direction, bâtiment",
        "description": "Directeurs du bâtiment qui gèrent les chantiers de construction et les projets immobiliers.",
        "mots_cles": [
            "directeur construction", "directeur bâtiment", "bâtiment",
            "construction", "chantier", "immobilier", "travaux", "ouvrage"
        ],
        "mots_exclusifs": ["directeur construction", "directeur bâtiment"],
        "synonymes": ["directeur de la construction"],
        "variations": ["responsable bâtiment", "chef de chantier"]
    },
    
    "1324": {
        "titre": "Directeurs et cadres de direction, approvisionnement, distribution et assimilés",
        "description": "Directeurs de l'approvisionnement et de la distribution qui gèrent la chaîne logistique et les stocks.",
        "mots_cles": [
            "directeur logistique", "directeur approvisionnement",
            "directeur distribution", "logistique", "approvisionnement",
            "distribution", "transport", "chaîne logistique", "stocks"
        ],
        "mots_exclusifs": ["directeur logistique", "directeur approvisionnement"],
        "synonymes": ["directeur de la logistique"],
        "variations": ["responsable approvisionnement", "supply chain director"]
    },
    
    "1330": {
        "titre": "Directeurs et cadres de direction, technologies de l'information et des communications",
        "description": "Directeurs des technologies de l'information qui gèrent les systèmes informatiques et l'infrastructure IT.",
        "mots_cles": [
            "directeur informatique", "DSI", "directeur technique", "CTO",
            "technologies information", "TIC", "IT", "systèmes information",
            "informatique", "digital", "infrastructure it"
        ],
        "mots_exclusifs": ["directeur informatique", "DSI", "CTO"],
        "synonymes": ["DSI", "directeur des systèmes d'information"],
        "variations": ["responsable informatique", "chief information officer"]
    },
    
    "1341": {
        "titre": "Cadres de direction, garde d'enfants",
        "description": "Cadres de direction spécialisés dans la garde d'enfants comme les directeurs de crèche ou de garderie.",
        "mots_cles": [
            "directeur crèche", "responsable garderie", "cadre petite enfance",
            "garde enfants", "crèche", "halte-garderie", "structure accueil"
        ],
        "mots_exclusifs": ["directeur crèche", "responsable garderie"],
        "synonymes": ["directeur de crèche"],
        "variations": ["responsable petite enfance"]
    },
    
    "1342": {
        "titre": "Cadres de direction, services de santé",
        "description": "Cadres de direction dans les services de santé comme les directeurs d'hôpital ou de clinique.",
        "mots_cles": [
            "directeur hôpital", "directeur clinique", "directeur santé",
            "cadre santé", "administration santé", "établissement santé",
            "hôpital", "clinique", "soins"
        ],
        "mots_exclusifs": ["directeur hôpital", "directeur clinique"],
        "synonymes": ["directeur d'établissement de santé"],
        "variations": ["responsable santé", "directeur médical"]
    },
    
    "1343": {
        "titre": "Cadres de direction, services aux personnes âgées",
        "description": "Cadres de direction dans les services aux personnes âgées comme les directeurs d'EHPAD ou de maison de retraite.",
        "mots_cles": [
            "directeur EHPAD", "directeur maison retraite", "cadre gérontologie",
            "personnes âgées", "EHPAD", "maison retraite", "établissement gériatrique"
        ],
        "mots_exclusifs": ["directeur EHPAD", "directeur maison retraite"],
        "synonymes": ["directeur de maison de retraite"],
        "variations": ["responsable gérontologie"]
    },
    
    "1344": {
        "titre": "Cadres de direction, services sociaux",
        "description": "Cadres de direction dans les services sociaux qui supervisent les programmes d'aide et d'action sociale.",
        "mots_cles": [
            "directeur services sociaux", "cadre action sociale",
            "services sociaux", "action sociale", "aide sociale", "travail social"
        ],
        "mots_exclusifs": ["directeur services sociaux"],
        "synonymes": ["directeur de l'action sociale"],
        "variations": ["responsable social"]
    },
    
    "1345": {
        "titre": "Cadres de direction, éducation",
        "description": "Cadres de direction dans l'éducation comme les directeurs d'école, proviseurs ou principaux.",
        "mots_cles": [
            "directeur école", "proviseur", "principal collège", "directeur établissement",
            "éducation", "enseignement", "école", "collège", "lycée", "université"
        ],
        "mots_exclusifs": ["proviseur", "principal collège"],
        "synonymes": ["proviseur", "principal"],
        "variations": ["chef d'établissement", "directeur d'école"]
    },
    
    "1346": {
        "titre": "Directeurs et cadres de direction, succursales de banque, services financiers et assurances",
        "description": "Directeurs de succursales bancaires, de services financiers et d'assurances qui gèrent les agences et les équipes.",
        "mots_cles": [
            "directeur banque", "directeur agence bancaire", "directeur assurance",
            "succursale", "banque", "assurance", "services financiers", "agence"
        ],
        "mots_exclusifs": ["directeur banque", "directeur agence bancaire"],
        "synonymes": ["directeur d'agence bancaire"],
        "variations": ["responsable agence", "directeur d'assurance"]
    },
    
    "1349": {
        "titre": "Autres cadres de direction, services spécialisés non classés ailleurs",
        "description": "Autres cadres de direction dans des services spécialisés qui ne sont pas classés ailleurs.",
        "mots_cles": [
            "directeur service spécialisé", "cadre direction", "responsable département",
            "service spécialisé", "direction", "gestion", "management"
        ],
        "mots_exclusifs": ["cadre direction"],
        "synonymes": ["cadre dirigeant"],
        "variations": ["responsable de service"]
    },
    
    "1411": {
        "titre": "Directeurs et gérants, hôtellerie",
        "description": "Directeurs et gérants d'établissements hôteliers qui supervisent l'hébergement et les services aux clients.",
        "mots_cles": [
            "directeur hôtel", "gérant hôtel", "hôtelier", "hôtellerie",
            "hôtel", "établissement hôtelier", "hébergement", "réception"
        ],
        "mots_exclusifs": ["directeur hôtel", "gérant hôtel", "hôtelier"],
        "synonymes": ["directeur d'hôtel", "hôtelier"],
        "variations": ["gestionnaire hôtelier", "manager hôtel"]
    },
    
    "1412": {
        "titre": "Directeurs et gérants, restauration",
        "description": "Directeurs et gérants d'établissements de restauration qui supervisent la cuisine et le service.",
        "mots_cles": [
            "directeur restaurant", "gérant restaurant", "restaurateur",
            "restauration", "restaurant", "établissement restauration", "carte"
        ],
        "mots_exclusifs": ["directeur restaurant", "gérant restaurant", "restaurateur"],
        "synonymes": ["directeur de restaurant", "restaurateur"],
        "variations": ["gestionnaire de restaurant", "manager restauration"]
    },
    
    "1420": {
        "titre": "Directeurs et gérants, commerce de détail et de gros",
        "description": "Directeurs et gérants dans le commerce de détail et de gros qui gèrent les magasins et les équipes de vente.",
        "mots_cles": [
            "directeur magasin", "gérant magasin", "responsable commerce",
            "commerce détail", "commerce gros", "magasin", "grande surface"
        ],
        "mots_exclusifs": ["directeur magasin", "gérant magasin"],
        "synonymes": ["directeur de magasin", "gérant de commerce"],
        "variations": ["responsable de point de vente", "manager retail"]
    },
    
    "1431": {
        "titre": "Directeurs et gérants, centres sportifs, centres de loisirs et centres culturels",
        "description": "Directeurs et gérants de centres sportifs, de loisirs et culturels qui organisent les activités et gèrent les installations.",
        "mots_cles": [
            "directeur centre sportif", "directeur centre loisirs",
            "directeur centre culturel", "sport", "loisirs", "culture",
            "centre sportif", "centre culturel"
        ],
        "mots_exclusifs": ["directeur centre sportif", "directeur centre culturel"],
        "synonymes": ["directeur de centre sportif"],
        "variations": ["responsable équipement sportif", "manager culturel"]
    },
    
    "1439": {
        "titre": "Gestionnaires de services professionnels non classés ailleurs",
        "description": "Gestionnaires de services professionnels divers qui ne sont pas classés dans d'autres catégories.",
        "mots_cles": [
            "gestionnaire service", "responsable service professionnel",
            "service professionnel", "gestion", "management"
        ],
        "mots_exclusifs": ["gestionnaire service"],
        "synonymes": ["gestionnaire de services"],
        "variations": ["responsable de service professionnel"]
    },
    
    # ============================================
    # CODES 2xxx - PROFESSIONS INTELLECTUELLES ET SCIENTIFIQUES
    # ============================================
    
    "2111": {
        "titre": "Physiciens et astronomes",
        "description": "Physiciens et astronomes qui étudient les lois de la physique, l'univers, les étoiles et les particules.",
        "mots_cles": [
            "physicien", "astronome", "astrophysicien", "cosmologue",
            "physique", "astronomie", "astrophysique", "univers", "étoile",
            "particule", "théorie", "expérience", "télescope"
        ],
        "mots_exclusifs": ["physicien", "astronome", "astrophysicien"],
        "synonymes": ["physicien", "astronome"],
        "variations": ["chercheur en physique", "scientifique spatial"]
    },
    
    "2112": {
        "titre": "Météorologues",
        "description": "Météorologues et climatologues qui étudient le climat, font des prévisions météo et analysent les phénomènes atmosphériques.",
        "mots_cles": [
            "météorologue", "climatologue", "prévisionniste", "météo",
            "climat", "prévision", "température", "pression", "vent",
            "précipitations", "modèle climatique", "satellite"
        ],
        "mots_exclusifs": ["météorologue", "climatologue", "prévisionniste"],
        "synonymes": ["météorologue", "climatologue"],
        "variations": ["spécialiste météo", "prévisionniste météo"]
    },
    
    "2113": {
        "titre": "Chimistes",
        "description": "Chimistes qui étudient la composition de la matière, réalisent des analyses et des synthèses en laboratoire.",
        "mots_cles": [
            "chimiste", "chercheur chimie", "analyste chimique",
            "chimie", "molécule", "réaction", "analyse", "synthèse",
            "formule", "composé", "laboratoire", "expérience"
        ],
        "mots_exclusifs": ["chimiste", "analyste chimique"],
        "synonymes": ["chimiste", "chercheur en chimie"],
        "variations": ["spécialiste chimie", "analyste chimique"]
    },
    
    "2114": {
        "titre": "Géologues et géophysiciens",
        "description": "Géologues et géophysiciens qui étudient la structure de la Terre, les roches, les minéraux et les phénomènes géologiques.",
        "mots_cles": [
            "géologue", "géophysicien", "géochimiste", "géoscientifique",
            "géologie", "roche", "minéral", "fossile", "sol", "sous-sol",
            "volcan", "séisme", "ressources", "exploration"
        ],
        "mots_exclusifs": ["géologue", "géophysicien", "géochimiste"],
        "synonymes": ["géologue", "géophysicien"],
        "variations": ["scientifique de la terre", "expert en géologie"]
    },
    
    "2120": {
        "titre": "Mathématiciens, actuaires et statisticiens",
        "description": "Mathématiciens, actuaires et statisticiens qui appliquent les mathématiques et les statistiques pour analyser des données et évaluer des risques.",
        "mots_cles": [
            "mathématicien", "statisticien", "actuaire", "data scientist",
            "mathématiques", "statistiques", "probabilités", "calcul",
            "modélisation", "analyse", "prévision", "risque"
        ],
        "mots_exclusifs": ["mathématicien", "actuaire", "statisticien"],
        "synonymes": ["mathématicien", "statisticien", "actuaire"],
        "variations": ["expert en statistiques", "analyste quantitatif"]
    },
    
    "2131": {
        "titre": "Biologistes, botanistes, zoologistes et assimilés",
        "description": "Biologistes, botanistes et zoologistes qui étudient le vivant, les animaux, les végétaux et les écosystèmes.",
        "mots_cles": [
            "biologiste", "botaniste", "zoologiste", "généticien", "écologue",
            "biologie", "botanique", "zoologie", "espèce", "animal", "végétal",
            "cellule", "gène", "écosystème", "biodiversité"
        ],
        "mots_exclusifs": ["biologiste", "botaniste", "zoologiste", "écologue"],
        "synonymes": ["biologiste", "chercheur en biologie"],
        "variations": ["scientifique du vivant", "spécialiste biodiversité"]
    },
    
    "2132": {
        "titre": "Agronomes et assimilés",
        "description": "Agronomes qui conseillent les agriculteurs et améliorent les techniques de production agricole.",
        "mots_cles": [
            "agronome", "ingénieur agronome", "spécialiste agriculture",
            "agronomie", "agriculture", "culture", "sol", "plante",
            "récolte", "engrais", "irrigation", "phytosanitaire"
        ],
        "mots_exclusifs": ["agronome", "ingénieur agronome"],
        "synonymes": ["agronome", "ingénieur agronome"],
        "variations": ["conseiller agricole", "expert en agronomie"]
    },
    
    "2133": {
        "titre": "Spécialistes de la protection de l'environnement",
        "description": "Spécialistes de la protection de l'environnement qui travaillent à préserver la nature et à réduire les impacts écologiques.",
        "mots_cles": [
            "écologue", "environnementaliste", "spécialiste environnement",
            "environnement", "écologie", "biodiversité", "protection",
            "conservation", "développement durable", "impact", "pollution"
        ],
        "mots_exclusifs": ["écologue", "environnementaliste"],
        "synonymes": ["écologue", "environnementaliste"],
        "variations": ["expert en environnement", "conseiller écologie"]
    },
    
    "2141": {
        "titre": "Spécialistes, sciences techniques de la production et de l'industrie",
        "description": "Ingénieurs et spécialistes techniques qui optimisent les processus de production et améliorent la qualité dans l'industrie.",
        "mots_cles": [
            "ingénieur production", "ingénieur industriel", "responsable production",
            "production", "industrie", "fabrication", "process", "chaîne",
            "usine", "atelier", "optimisation", "qualité"
        ],
        "mots_exclusifs": ["ingénieur production", "ingénieur industriel"],
        "synonymes": ["ingénieur de production", "ingénieur industriel"],
        "variations": ["responsable production", "technicien industriel"]
    },
    
    "2142": {
        "titre": "Ingénieurs civils",
        "description": "Ingénieurs civils qui conçoivent et supervisent la construction de bâtiments, ponts, routes et autres infrastructures.",
        "mots_cles": [
            "ingénieur civil", "ingénieur génie civil", "ingénieur travaux publics",
            "construction", "bâtiment", "pont", "route", "barrage",
            "structure", "génie civil", "chantier", "béton", "acier"
        ],
        "mots_exclusifs": ["ingénieur civil", "ingénieur génie civil"],
        "synonymes": ["ingénieur en génie civil", "ingénieur travaux publics"],
        "variations": ["ingénieur structure", "ingénieur BTP"]
    },
    
    "2143": {
        "titre": "Ingénieurs écologistes",
        "description": "Ingénieurs écologistes qui conçoivent des solutions pour protéger l'environnement et traiter les pollutions.",
        "mots_cles": [
            "ingénieur environnement", "ingénieur écologue",
            "environnement", "dépollution", "déchet", "eau", "air",
            "traitement", "recyclage", "impact environnemental"
        ],
        "mots_exclusifs": ["ingénieur environnement", "ingénieur écologue"],
        "synonymes": ["ingénieur en environnement"],
        "variations": ["ingénieur développement durable", "ingénieur QSE"]
    },
    
    "2144": {
        "titre": "Ingénieurs mécaniciens",
        "description": "Ingénieurs mécaniciens qui conçoivent et développent des systèmes mécaniques, des moteurs et des machines.",
        "mots_cles": [
            "ingénieur mécanicien", "ingénieur mécanique", "concepteur mécanique",
            "mécanique", "moteur", "pièce", "engrenage", "mécanisme",
            "conception", "CAO", "simulation", "résistance matériaux"
        ],
        "mots_exclusifs": ["ingénieur mécanicien", "ingénieur mécanique"],
        "synonymes": ["ingénieur en mécanique"],
        "variations": ["concepteur mécanique", "ingénieur R&D mécanique"]
    },
    
    "2145": {
        "titre": "Ingénieurs chimistes",
        "description": "Ingénieurs chimistes qui développent et optimisent les procédés chimiques dans l'industrie.",
        "mots_cles": [
            "ingénieur chimiste", "ingénieur procédés", "ingénieur génie chimique",
            "chimie industrielle", "réaction", "procédé", "réacteur",
            "formulation", "synthèse", "transformation", "raffinage"
        ],
        "mots_exclusifs": ["ingénieur chimiste", "ingénieur procédés"],
        "synonymes": ["ingénieur en génie chimique"],
        "variations": ["ingénieur en chimie industrielle"]
    },
    
    "2146": {
        "titre": "Ingénieurs des mines, ingénieurs métallurgistes et assimilés",
        "description": "Ingénieurs des mines et métallurgistes qui gèrent l'extraction des minerais et la transformation des métaux.",
        "mots_cles": [
            "ingénieur mines", "ingénieur métallurgiste", "ingénieur minier",
            "mine", "minerai", "métal", "acier", "aluminium",
            "extraction", "métallurgie", "traitement minerai", "fonderie"
        ],
        "mots_exclusifs": ["ingénieur mines", "ingénieur métallurgiste"],
        "synonymes": ["ingénieur minier", "ingénieur métallurgiste"],
        "variations": ["ingénieur en exploitation minière"]
    },
    
    "2149": {
        "titre": "Spécialistes, sciences techniques non classés ailleurs",
        "description": "Spécialistes en sciences techniques dans des domaines non classés ailleurs.",
        "mots_cles": [
            "spécialiste technique", "ingénieur divers", "sciences techniques",
            "technique", "spécialité", "divers"
        ],
        "mots_exclusifs": [],
        "synonymes": ["spécialiste technique"],
        "variations": ["expert technique", "ingénieur spécialisé"]
    },
    
    "2151": {
        "titre": "Ingénieurs électriciens",
        "description": "Ingénieurs électriciens qui conçoivent et développent des systèmes électriques et des réseaux de distribution.",
        "mots_cles": [
            "ingénieur électricien", "ingénieur électrique", "électricité",
            "courant", "tension", "circuit", "installation électrique",
            "réseau électrique", "puissance", "distribution"
        ],
        "mots_exclusifs": ["ingénieur électricien"],
        "synonymes": ["ingénieur en électricité"],
        "variations": ["ingénieur électrotechnicien"]
    },
    
    "2152": {
        "titre": "Ingénieurs électroniciens",
        "description": "Ingénieurs électroniciens qui conçoivent des circuits électroniques et des systèmes embarqués.",
        "mots_cles": [
            "ingénieur électronicien", "ingénieur électronique",
            "électronique", "circuit imprimé", "composant", "carte électronique",
            "système embarqué", "signal", "microprocesseur"
        ],
        "mots_exclusifs": ["ingénieur électronicien"],
        "synonymes": ["ingénieur en électronique"],
        "variations": ["ingénieur systèmes embarqués", "hardware engineer"]
    },
    
    "2153": {
        "titre": "Spécialistes des télécommunications",
        "description": "Spécialistes des télécommunications qui conçoivent et gèrent les réseaux de communication.",
        "mots_cles": [
            "ingénieur télécoms", "spécialiste télécommunications",
            "télécommunications", "réseau", "transmission", "fibre optique",
            "sans fil", "antenne", "communication", "signal"
        ],
        "mots_exclusifs": ["ingénieur télécoms", "spécialiste télécommunications"],
        "synonymes": ["ingénieur en télécommunications"],
        "variations": ["expert réseaux", "spécialiste télécom"]
    },
    
    "2161": {
        "titre": "Architectes, bâtiment",
        "description": "Architectes qui conçoivent des bâtiments et supervisent leur construction.",
        "mots_cles": [
            "architecte", "architecte bâtiment", "maître œuvre",
            "conception", "plan", "dessin", "esquisse", "permis construire",
            "chantier", "façade", "volume", "matériaux", "structure"
        ],
        "mots_exclusifs": ["architecte", "maître œuvre"],
        "synonymes": ["architecte DPLG", "architecte HMONP"],
        "variations": ["architecte d'intérieur", "maître d'œuvre"]
    },
    
    "2162": {
        "titre": "Architectes paysagistes",
        "description": "Architectes paysagistes qui conçoivent et aménagent des espaces extérieurs comme les jardins et les parcs.",
        "mots_cles": [
            "architecte paysagiste", "paysagiste", "aménagement paysager",
            "jardin", "parc", "espace vert", "plantation", "végétal",
            "terrain", "aménagement extérieur"
        ],
        "mots_exclusifs": ["architecte paysagiste", "paysagiste"],
        "synonymes": ["paysagiste", "architecte du paysage"],
        "variations": ["concepteur jardin", "aménageur paysager"]
    },
    
    "2163": {
        "titre": "Concepteurs modélistes de produits et de vêtements",
        "description": "Concepteurs et modélistes qui créent des produits, des vêtements et des accessoires.",
        "mots_cles": [
            "concepteur produit", "modéliste", "styliste", "designer produit",
            "création", "mode", "vêtement", "accessoire", "prototype",
            "patron", "collection", "tissu"
        ],
        "mots_exclusifs": ["modéliste", "styliste", "designer produit"],
        "synonymes": ["styliste", "designer", "modéliste"],
        "variations": ["créateur de mode", "designer industriel"]
    },
    
    "2164": {
        "titre": "Urbanistes et ingénieurs de la circulation routière",
        "description": "Urbanistes et ingénieurs de la circulation qui planifient l'aménagement des villes et des réseaux de transport.",
        "mots_cles": [
            "urbaniste", "ingénieur circulation", "planificateur urbain",
            "urbanisme", "ville", "aménagement", "circulation", "trafic",
            "transport", "voirie", "espace public"
        ],
        "mots_exclusifs": ["urbaniste", "ingénieur circulation"],
        "synonymes": ["urbaniste", "aménageur urbain"],
        "variations": ["planificateur urbain", "ingénieur trafic"]
    },
    
    "2165": {
        "titre": "Cartographes et géomètres",
        "description": "Cartographes et géomètres qui réalisent des cartes, des plans et mesurent le terrain.",
        "mots_cles": [
            "cartographe", "géomètre", "topographe", "géomaticien",
            "carte", "plan", "mesure", "terrain", "bornage", "levé",
            "SIG", "système information géographique"
        ],
        "mots_exclusifs": ["cartographe", "géomètre", "topographe"],
        "synonymes": ["géomètre", "topographe", "cartographe"],
        "variations": ["géomètre-expert", "technicien SIG"]
    },
    
    "2166": {
        "titre": "Concepteurs graphiques, multimédia - graphistes",
        "description": "Graphistes et concepteurs multimédia qui créent des visuels pour la communication et le web.",
        "mots_cles": [
            "graphiste", "designer graphique", "concepteur multimédia",
            "création graphique", "logo", "affiche", "mise en page",
            "typographie", "couleur", "illustration", "webdesign"
        ],
        "mots_exclusifs": ["graphiste", "designer graphique"],
        "synonymes": ["graphiste", "designer", "webdesigner"],
        "variations": ["directeur artistique", "infographiste"]
    },
    
    "2211": {
        "titre": "Médecins généralistes",
        "description": "Médecins généralistes qui diagnostiquent et traitent les maladies courantes, suivent les patients et orientent vers des spécialistes.",
        "mots_cles": [
            "médecin généraliste", "généraliste", "docteur", "médecin traitant",
            "consultation", "diagnostic", "prescription", "examen clinique",
            "traitement", "patient", "maladie", "santé", "ordonnance"
        ],
        "mots_exclusifs": ["médecin généraliste", "généraliste"],
        "synonymes": ["docteur", "médecin traitant"],
        "variations": ["omnipraticien", "praticien"]
    },
    
    "2212": {
        "titre": "Médecins spécialistes",
        "description": "Médecins spécialistes qui traitent des pathologies spécifiques dans leur domaine de spécialité.",
        "mots_cles": [
            "médecin spécialiste", "spécialiste", "cardiologue", "dermatologue",
            "pédiatre", "gynécologue", "neurologue", "radiologue",
            "chirurgien", "spécialité médicale", "examen approfondi"
        ],
        "mots_exclusifs": ["médecin spécialiste", "cardiologue", "dermatologue"],
        "synonymes": ["spécialiste", "docteur spécialisé"],
        "variations": ["chirurgien", "pédiatre", "radiologue"]
    },
    
    "2221": {
        "titre": "Cadres infirmiers",
        "description": "Cadres infirmiers qui supervisent les équipes soignantes et organisent les soins dans les établissements de santé.",
        "mots_cles": [
            "infirmier cadre", "cadre infirmier", "infirmier superviseur",
            "soins", "équipe soignante", "organisation soins", "management santé"
        ],
        "mots_exclusifs": ["infirmier cadre", "cadre infirmier"],
        "synonymes": ["cadre de santé", "infirmier superviseur"],
        "variations": ["responsable soins", "coordinateur paramédical"]
    },
    
    "2222": {
        "titre": "Sages-femmes",
        "description": "Sages-femmes qui accompagnent les femmes pendant la grossesse, l'accouchement et la période post-natale.",
        "mots_cles": [
            "sage-femme", "maïeuticien", "accouchement", "naissance",
            "grossesse", "suivi grossesse", "maternité", "nouveau-né",
            "post-partum", "prénatal"
        ],
        "mots_exclusifs": ["sage-femme", "maïeuticien"],
        "synonymes": ["sage-femme", "maïeuticien"],
        "variations": ["accoucheuse", "sage-femme libérale"]
    },
    
    "2230": {
        "titre": "Spécialistes des médecines traditionnelles et des médecines complémentaires",
        "description": "Pratiquants de médecines traditionnelles ou complémentaires comme l'acupuncture, l'homéopathie ou la naturopathie.",
        "mots_cles": [
            "médecine traditionnelle", "médecine complémentaire", "acupuncteur",
            "homéopathe", "naturopathe", "plante médicinale", "soin naturel"
        ],
        "mots_exclusifs": ["acupuncteur", "homéopathe", "naturopathe"],
        "synonymes": ["praticien de santé naturelle"],
        "variations": ["thérapeute alternatif", "spécialiste médecine douce"]
    },
    
    "2240": {
        "titre": "Praticiens paramédicaux",
        "description": "Praticiens paramédicaux qui prodiguent des soins et des thérapies complémentaires aux traitements médicaux.",
        "mots_cles": [
            "paramédical", "praticien paramédical", "auxiliaire médical",
            "soin paramédical", "rééducation", "thérapie"
        ],
        "mots_exclusifs": ["paramédical", "praticien paramédical"],
        "synonymes": ["professionnel paramédical"],
        "variations": ["technicien de santé", "auxiliaire médical"]
    },
    
    "2250": {
        "titre": "Vétérinaires",
        "description": "Vétérinaires qui soignent les animaux, diagnostiquent les maladies et assurent leur suivi médical.",
        "mots_cles": [
            "vétérinaire", "docteur vétérinaire", "médecine vétérinaire",
            "animal", "animal domestique", "bétail", "soin animal",
            "consultation vétérinaire", "vaccin animal"
        ],
        "mots_exclusifs": ["vétérinaire", "docteur vétérinaire"],
        "synonymes": ["vétérinaire"],
        "variations": ["praticien vétérinaire", "docteur en médecine vétérinaire"]
    },
    
    "2261": {
        "titre": "Dentistes",
        "description": "Dentistes qui soignent les dents, traitent les caries et réalisent des prothèses dentaires.",
        "mots_cles": [
            "dentiste", "chirurgien-dentiste", "dent", "carie",
            "soin dentaire", "détartrage", "prothèse dentaire", "orthodontie",
            "radiographie dentaire", "extraction dentaire"
        ],
        "mots_exclusifs": ["dentiste", "chirurgien-dentiste"],
        "synonymes": ["dentiste", "chirurgien-dentiste"],
        "variations": ["praticien dentaire", "odontologiste"]
    },
    
    "2262": {
        "titre": "Pharmaciens",
        "description": "Pharmaciens qui délivrent des médicaments, conseillent les patients et assurent le bon usage des traitements.",
        "mots_cles": [
            "pharmacien", "pharmacie", "médicament", "ordonnance",
            "dispensation", "conseil pharmaceutique", "préparation", "comprimé",
            "officine", "laboratoire pharmaceutique"
        ],
        "mots_exclusifs": ["pharmacien", "préparateur en pharmacie"],
        "synonymes": ["pharmacien", "docteur en pharmacie"],
        "variations": ["pharmacien d'officine", "pharmacien hospitalier"]
    },
    
    "2263": {
        "titre": "Spécialistes de la salubrité de l'environnement, de l'hygiène et de la santé au travail",
        "description": "Spécialistes qui contrôlent l'hygiène, la salubrité des environnements et préviennent les risques professionnels.",
        "mots_cles": [
            "hygiéniste", "spécialiste santé travail", "inspecteur hygiène",
            "salubrité", "hygiène", "santé au travail", "prévention risques",
            "conditions travail", "sécurité", "environnement"
        ],
        "mots_exclusifs": ["hygiéniste", "spécialiste santé travail"],
        "synonymes": ["inspecteur d'hygiène", "préventeur"],
        "variations": ["responsable HSE", "ingénieur sécurité"]
    },
    
    "2264": {
        "titre": "Physiothérapeutes",
        "description": "Physiothérapeutes qui rééduquent les patients après un traumatisme ou une maladie par des massages et des exercices.",
        "mots_cles": [
            "physiothérapeute", "kinésithérapeute", "kiné", "rééducation",
            "massage", "mobilisation", "réadaptation", "muscle", "articulation",
            "rééducation fonctionnelle", "traumatologie"
        ],
        "mots_exclusifs": ["physiothérapeute", "kinésithérapeute"],
        "synonymes": ["kinésithérapeute", "kiné"],
        "variations": ["masseur-kinésithérapeute", "rééducateur"]
    },
    
    "2265": {
        "titre": "Diététiciens et spécialistes de la nutrition",
        "description": "Diététiciens et nutritionnistes qui conseillent sur l'alimentation et élaborent des régimes adaptés.",
        "mots_cles": [
            "diététicien", "nutritionniste", "alimentation", "nutrition",
            "régime", "conseil nutritionnel", "équilibre alimentaire",
            "repas", "aliment", "besoin nutritionnel"
        ],
        "mots_exclusifs": ["diététicien", "nutritionniste"],
        "synonymes": ["diététicien", "nutritionniste"],
        "variations": ["conseiller en nutrition", "spécialiste alimentation"]
    },
    
    "2266": {
        "titre": "Audiologistes et orthophonistes",
        "description": "Audiologistes et orthophonistes qui traitent les troubles de l'audition, de la parole et du langage.",
        "mots_cles": [
            "audiologiste", "orthophoniste", "audition", "ouïe", "parole",
            "langage", "rééducation orthophonique", "trouble audition",
            "bilan auditif", "prothèse auditive"
        ],
        "mots_exclusifs": ["audiologiste", "orthophoniste"],
        "synonymes": ["orthophoniste", "audiologiste"],
        "variations": ["spécialiste audition", "rééducateur langage"]
    },
    
    "2267": {
        "titre": "Optométristes",
        "description": "Optométristes qui mesurent la vision et prescrivent des corrections optiques comme les lunettes.",
        "mots_cles": [
            "optométriste", "opticien", "vision", "œil", "lunettes",
            "verres correcteurs", "examen visuel", "acuité visuelle",
            "défaut visuel", "correction optique"
        ],
        "mots_exclusifs": ["optométriste", "opticien"],
        "synonymes": ["opticien", "optométriste"],
        "variations": ["opticien-lunetier", "spécialiste vision"]
    },
    
    "2269": {
        "titre": "Spécialistes de la santé non classés ailleurs",
        "description": "Spécialistes de la santé dans des domaines non classés ailleurs.",
        "mots_cles": [
            "spécialiste santé", "professionnel santé", "paramédical divers",
            "santé", "soin", "thérapie", "spécialité"
        ],
        "mots_exclusifs": [],
        "synonymes": ["professionnel de santé"],
        "variations": ["spécialiste médical", "expert santé"]
    },
    
    "2310": {
        "titre": "Professeurs d'université et d'établissements d'enseignement supérieur",
        "description": "Professeurs d'université qui enseignent et mènent des recherches dans l'enseignement supérieur.",
        "mots_cles": [
            "professeur université", "enseignant chercheur", "maître conférences",
            "université", "faculté", "enseignement supérieur", "recherche",
            "cours magistral", "thèse", "publication scientifique"
        ],
        "mots_exclusifs": ["professeur université", "enseignant chercheur", "maître conférences"],
        "synonymes": ["enseignant-chercheur", "professeur d'université"],
        "variations": ["maître de conférences", "chercheur"]
    },
    
    "2320": {
        "titre": "Professeurs, enseignement technique et professionnel",
        "description": "Professeurs qui enseignent des matières techniques et professionnelles dans les lycées et centres de formation.",
        "mots_cles": [
            "professeur technique", "enseignant professionnel", "formateur technique",
            "lycée professionnel", "enseignement technique", "apprentissage",
            "atelier", "formation professionnelle", "compétence"
        ],
        "mots_exclusifs": ["professeur technique", "enseignant professionnel"],
        "synonymes": ["enseignant en lycée professionnel"],
        "variations": ["formateur technique", "professeur de l'enseignement technique"]
    },
    
    "2330": {
        "titre": "Professeurs, enseignement secondaire",
        "description": "Professeurs du secondaire qui enseignent dans les collèges et lycées.",
        "mots_cles": [
            "professeur lycée", "professeur collège", "enseignant secondaire",
            "lycée", "collège", "enseignement secondaire", "cours", "classe",
            "discipline", "élève", "programme scolaire"
        ],
        "mots_exclusifs": ["professeur lycée", "professeur collège"],
        "synonymes": ["enseignant du secondaire", "professeur certifié"],
        "variations": ["professeur agrégé", "enseignant en lycée"]
    },
    
    "2341": {
        "titre": "Instituteurs, enseignement primaire",
        "description": "Instituteurs et professeurs des écoles qui enseignent aux enfants en maternelle et en primaire.",
        "mots_cles": [
            "instituteur", "professeur écoles", "enseignant primaire",
            "école primaire", "élémentaire", "maternelle", "classe",
            "élève", "apprendre", "lire", "écrire", "compter"
        ],
        "mots_exclusifs": ["instituteur", "professeur écoles"],
        "synonymes": ["instituteur", "professeur des écoles"],
        "variations": ["maître d'école", "enseignant du primaire"]
    },
    
    "2342": {
        "titre": "Educateurs de la petite enfance",
        "description": "Éducateurs de la petite enfance qui accompagnent le développement des jeunes enfants en crèche ou en maternelle.",
        "mots_cles": [
            "éducateur petite enfance", "auxiliaire puériculture", "éducateur jeunes enfants",
            "petite enfance", "crèche", "maternelle", "enfant", "éveil",
            "activité éducative", "développement enfant"
        ],
        "mots_exclusifs": ["éducateur petite enfance", "éducateur jeunes enfants"],
        "synonymes": ["éducateur de jeunes enfants"],
        "variations": ["auxiliaire de crèche", "animateur petite enfance"]
    },
    
    "2351": {
        "titre": "Spécialistes des méthodes d'enseignement",
        "description": "Spécialistes qui développent des méthodes d'enseignement et forment les enseignants.",
        "mots_cles": [
            "spécialiste pédagogie", "conseiller pédagogique", "ingénieur pédagogique",
            "méthode enseignement", "pédagogie", "didactique", "formation enseignants",
            "innovation pédagogique", "ressource éducative"
        ],
        "mots_exclusifs": ["spécialiste pédagogie", "conseiller pédagogique"],
        "synonymes": ["conseiller pédagogique", "ingénieur pédagogique"],
        "variations": ["responsable formation", "consultant en éducation"]
    },
    
    "2352": {
        "titre": "Enseignants, éducation spécialisée",
        "description": "Enseignants spécialisés qui accompagnent des élèves en situation de handicap ou en difficulté d'apprentissage.",
        "mots_cles": [
            "enseignant spécialisé", "éducateur spécialisé", "instituteur spécialisé",
            "éducation spécialisée", "handicap", "difficulté apprentissage",
            "adaptation scolaire", "soutien", "inclusion"
        ],
        "mots_exclusifs": ["enseignant spécialisé", "éducateur spécialisé"],
        "synonymes": ["enseignant spécialisé", "éducateur spécialisé"],
        "variations": ["instituteur spécialisé", "professeur adapté"]
    },
    
    "2353": {
        "titre": "Autres professeurs de langues",
        "description": "Professeurs de langues étrangères dans divers contextes éducatifs.",
        "mots_cles": [
            "professeur langues", "enseignant langues", "formateur langues",
            "langue étrangère", "anglais", "espagnol", "allemand", "cours langue",
            "apprentissage linguistique", "traduction"
        ],
        "mots_exclusifs": ["professeur langues"],
        "synonymes": ["enseignant de langues"],
        "variations": ["formateur linguistique", "professeur d'anglais"]
    },
    
    "2354": {
        "titre": "Autres professeurs de musique",
        "description": "Professeurs de musique qui enseignent la théorie musicale et la pratique d'instruments.",
        "mots_cles": [
            "professeur musique", "enseignant musique", "formateur musical",
            "musique", "instrument", "solfège", "conservatoire", "cours musique",
            "éducation musicale", "pratique instrumentale"
        ],
        "mots_exclusifs": ["professeur musique"],
        "synonymes": ["enseignant de musique"],
        "variations": ["professeur de conservatoire", "musicien pédagogue"]
    },
    
    "2355": {
        "titre": "Autres professeurs de disciplines artistiques",
        "description": "Professeurs qui enseignent diverses disciplines artistiques.",
        "mots_cles": [
            "professeur art", "enseignant artistique", "formateur art",
            "art", "dessin", "peinture", "sculpture", "histoire art",
            "création artistique", "atelier artistique"
        ],
        "mots_exclusifs": ["professeur art"],
        "synonymes": ["enseignant en arts"],
        "variations": ["professeur d'arts plastiques", "animateur culturel"]
    },
    
    "2356": {
        "titre": "Formateurs en technologies de l'information",
        "description": "Formateurs qui enseignent l'informatique et les technologies de l'information.",
        "mots_cles": [
            "formateur informatique", "enseignant informatique", "formateur TIC",
            "informatique", "technologie information", "programmation",
            "logiciel", "formation professionnelle", "compétence numérique"
        ],
        "mots_exclusifs": ["formateur informatique"],
        "synonymes": ["formateur en informatique"],
        "variations": ["enseignant en nouvelles technologies", "coach numérique"]
    },
    
    "2359": {
        "titre": "Spécialistes de l'enseignement, non classés ailleurs",
        "description": "Spécialistes de l'enseignement dans des domaines non classés ailleurs.",
        "mots_cles": [
            "spécialiste enseignement", "pédagogue", "formateur divers",
            "enseignement", "formation", "pédagogie", "éducation"
        ],
        "mots_exclusifs": [],
        "synonymes": ["pédagogue", "formateur"],
        "variations": ["consultant pédagogique", "expert en éducation"]
    },
    
    "2411": {
        "titre": "Cadres comptables",
        "description": "Cadres comptables qui supervisent la comptabilité et les états financiers d'une organisation.",
        "mots_cles": [
            "cadre comptable", "expert-comptable", "chef comptable",
            "comptabilité", "bilan", "compte résultat", "déclaration",
            "TVA", "paie", "facture", "écriture", "clôture"
        ],
        "mots_exclusifs": ["cadre comptable", "expert-comptable", "chef comptable"],
        "synonymes": ["expert-comptable", "chef comptable"],
        "variations": ["directeur comptable", "responsable comptabilité"]
    },
    
    "2412": {
        "titre": "Conseillers en finances et investissements",
        "description": "Conseillers financiers qui aident les clients à gérer leur patrimoine et à faire des investissements.",
        "mots_cles": [
            "conseiller financier", "conseiller investissement", "gestion patrimoine",
            "finance", "investissement", "placement", "épargne", "conseil financier",
            "gestion actifs", "portefeuille"
        ],
        "mots_exclusifs": ["conseiller financier", "conseiller investissement"],
        "synonymes": ["conseiller en gestion de patrimoine"],
        "variations": ["gestionnaire de patrimoine", "planificateur financier"]
    },
    
    "2413": {
        "titre": "Analystes financiers",
        "description": "Analystes financiers qui évaluent la santé financière des entreprises et conseillent sur les investissements.",
        "mots_cles": [
            "analyste financier", "analyste finance", "analyse financière",
            "marché financier", "titre", "action", "obligation", "valorisation",
            "rapport financier", "prévision", "recommandation"
        ],
        "mots_exclusifs": ["analyste financier"],
        "synonymes": ["analyste financier", "analyste en investissement"],
        "variations": ["analyste actions", "analyste crédit"]
    },
    
    "2421": {
        "titre": "Analystes, gestion et organisation",
        "description": "Analystes qui étudient et améliorent l'organisation et les processus des entreprises.",
        "mots_cles": [
            "analyste gestion", "consultant organisation", "analyste organisation",
            "gestion", "organisation", "processus", "optimisation",
            "efficacité", "performance", "méthode", "recommandation"
        ],
        "mots_exclusifs": ["analyste gestion", "consultant organisation"],
        "synonymes": ["consultant en organisation"],
        "variations": ["analyste de processus", "conseiller en management"]
    },
    
    "2422": {
        "titre": "Spécialistes, administration et politiques",
        "description": "Spécialistes qui analysent et élaborent des politiques publiques et des programmes administratifs.",
        "mots_cles": [
            "spécialiste administration", "analyste politiques", "conseiller politiques",
            "administration publique", "politique publique", "réglementation",
            "analyse", "recommandation", "évaluation"
        ],
        "mots_exclusifs": ["spécialiste administration", "analyste politiques"],
        "synonymes": ["analyste des politiques publiques"],
        "variations": ["conseiller en politiques", "expert en administration"]
    },
    
    "2423": {
        "titre": "Spécialistes, ressources humaines et évolution de carrière",
        "description": "Spécialistes des ressources humaines qui accompagnent l'évolution professionnelle des employés.",
        "mots_cles": [
            "spécialiste RH", "conseiller carrière", "gestion carrière",
            "ressources humaines", "évolution professionnelle", "développement carrière",
            "recrutement", "formation", "compétences"
        ],
        "mots_exclusifs": ["spécialiste RH", "conseiller carrière"],
        "synonymes": ["consultant RH", "conseiller en évolution professionnelle"],
        "variations": ["gestionnaire de carrières", "coach professionnel"]
    },
    
    "2424": {
        "titre": "Spécialistes de la formation du personnel",
        "description": "Spécialistes qui conçoivent et organisent la formation du personnel dans les organisations.",
        "mots_cles": [
            "spécialiste formation", "responsable formation", "développeur compétences",
            "formation professionnelle", "développement compétences",
            "plan formation", "évaluation formation", "ingénierie formation"
        ],
        "mots_exclusifs": ["spécialiste formation", "responsable formation"],
        "synonymes": ["responsable formation", "ingénieur de formation"],
        "variations": ["coordinateur formation", "développeur RH"]
    },
    
    "2431": {
        "titre": "Spécialistes de la publicité et de la commercialisation",
        "description": "Spécialistes qui conçoivent et mettent en œuvre des campagnes publicitaires et marketing.",
        "mots_cles": [
            "spécialiste publicité", "spécialiste marketing", "chargé marketing",
            "publicité", "marketing", "campagne", "promotion", "communication",
            "étude marché", "stratégie marketing", "marque"
        ],
        "mots_exclusifs": ["spécialiste publicité", "spécialiste marketing"],
        "synonymes": ["chargé de marketing", "responsable publicité"],
        "variations": ["chef de produit", "brand manager"]
    },
    
    "2432": {
        "titre": "Spécialistes des relations publiques",
        "description": "Spécialistes des relations publiques qui gèrent l'image et les relations avec les médias.",
        "mots_cles": [
            "spécialiste RP", "chargé relations publiques", "attaché presse",
            "relations publiques", "relations presse", "communication externe",
            "image", "réputation", "événement", "médias"
        ],
        "mots_exclusifs": ["spécialiste RP", "chargé relations publiques"],
        "synonymes": ["attaché de presse", "chargé des relations publiques"],
        "variations": ["responsable communication", "consultant RP"]
    },
    
    "2433": {
        "titre": "Spécialistes des ventes, secteurs médical et technique (à l'exception des TIC)",
        "description": "Commerciaux spécialisés dans la vente de produits médicaux ou techniques (hors informatique).",
        "mots_cles": [
            "délégué médical", "commercial technique", "technico-commercial",
            "vente médical", "vente technique", "équipement médical",
            "matériel technique", "client professionnel", "démonstration"
        ],
        "mots_exclusifs": ["délégué médical", "technico-commercial"],
        "synonymes": ["délégué médical", "technico-commercial"],
        "variations": ["commercial spécialisé", "ingénieur commercial"]
    },
    
    "2434": {
        "titre": "Spécialistes des ventes, technologies de l'information et des communications",
        "description": "Commerciaux spécialisés dans la vente de produits et services informatiques et télécoms.",
        "mots_cles": [
            "commercial IT", "vendeur logiciel", "commercial télécoms",
            "vente informatique", "vente logiciel", "solution IT",
            "équipement télécom", "client entreprise", "conseil technique"
        ],
        "mots_exclusifs": ["commercial IT", "vendeur logiciel"],
        "synonymes": ["commercial en informatique"],
        "variations": ["ingénieur d'affaires IT", "account manager"]
    },
    
    "2511": {
        "titre": "Analystes de systèmes",
        "description": "Analystes qui conçoivent et spécifient des systèmes informatiques répondant aux besoins des utilisateurs.",
        "mots_cles": [
            "analyste systèmes", "architecte système", "concepteur système",
            "analyse", "conception", "système information", "spécification",
            "besoin utilisateur", "solution technique", "intégration"
        ],
        "mots_exclusifs": ["analyste systèmes", "architecte système"],
        "synonymes": ["analyste fonctionnel", "architecte SI"],
        "variations": ["consultant AMOA", "concepteur système d'information"]
    },
    
    "2512": {
        "titre": "Concepteurs de logiciels",
        "description": "Concepteurs et développeurs qui créent des logiciels et des applications informatiques.",
        "mots_cles": [
            "concepteur logiciel", "développeur", "programmeur",
            "logiciel", "développement", "code", "programmation",
            "application", "site web", "base données", "framework"
        ],
        "mots_exclusifs": ["concepteur logiciel", "développeur", "programmeur"],
        "synonymes": ["développeur", "programmeur", "ingénieur logiciel"],
        "variations": ["développeur web", "développeur mobile", "software engineer"]
    },
    
    "2513": {
        "titre": "Concepteurs de sites Internet et de multimédia",
        "description": "Concepteurs qui créent des sites web et des contenus multimédias.",
        "mots_cles": [
            "concepteur web", "webdesigner", "développeur web",
            "site internet", "site web", "multimédia", "interface",
            "ergonomie", "frontend", "backend", "responsive"
        ],
        "mots_exclusifs": ["concepteur web", "webdesigner"],
        "synonymes": ["webdesigner", "développeur web"],
        "variations": ["intégrateur web", "UI/UX designer"]
    },
    
    "2514": {
        "titre": "Programmeurs d'applications",
        "description": "Programmeurs qui développent et maintiennent des applications logicielles.",
        "mots_cles": [
            "programmeur applications", "développeur applications",
            "application", "mobile", "desktop", "programmation",
            "codage", "test", "déploiement", "maintenance"
        ],
        "mots_exclusifs": ["programmeur applications"],
        "synonymes": ["développeur d'applications"],
        "variations": ["programmeur logiciel", "codeur"]
    },
    
    "2519": {
        "titre": "Concepteurs et analystes de logiciels, et concepteurs de multimédia non classés ailleurs",
        "description": "Professionnels de la conception logicielle et multimédia dans des domaines non classés ailleurs.",
        "mots_cles": [
            "concepteur logiciel divers", "analyste logiciel divers",
            "concepteur multimédia divers", "logiciel", "multimédia", "création"
        ],
        "mots_exclusifs": [],
        "synonymes": ["expert informatique"],
        "variations": ["spécialiste logiciel", "consultant multimédia"]
    },
    
    "2521": {
        "titre": "Spécialistes des bases de données",
        "description": "Spécialistes qui conçoivent, gèrent et optimisent des bases de données.",
        "mots_cles": [
            "administrateur base données", "DBA", "concepteur base données",
            "base données", "SQL", "modélisation", "optimisation",
            "gestion données", "intégrité", "sauvegarde"
        ],
        "mots_exclusifs": ["administrateur base données", "DBA"],
        "synonymes": ["DBA", "administrateur de base de données"],
        "variations": ["ingénieur données", "data manager"]
    },
    
    "2522": {
        "titre": "Administrateurs de systèmes",
        "description": "Administrateurs qui gèrent et maintiennent les systèmes informatiques et les serveurs.",
        "mots_cles": [
            "administrateur système", "sysadmin", "gestion serveur",
            "système", "serveur", "réseau", "sécurité", "installation",
            "maintenance", "sauvegarde", "disponibilité"
        ],
        "mots_exclusifs": ["administrateur système", "sysadmin"],
        "synonymes": ["sysadmin", "ingénieur système"],
        "variations": ["administrateur infrastructure", "exploitant IT"]
    },
    
    "2523": {
        "titre": "Spécialistes des réseaux d'ordinateurs",
        "description": "Spécialistes qui conçoivent, déploient et maintiennent des réseaux informatiques.",
        "mots_cles": [
            "administrateur réseau", "ingénieur réseau", "technicien réseau",
            "réseau", "routeur", "switch", "TCP/IP", "LAN", "WAN",
            "sécurité réseau", "firewall", "connectivité"
        ],
        "mots_exclusifs": ["administrateur réseau", "ingénieur réseau"],
        "synonymes": ["ingénieur réseaux", "architecte réseau"],
        "variations": ["technicien réseau", "responsable infrastructure réseau"]
    },
    
    "2529": {
        "titre": "Spécialistes des bases de données et des réseaux d'ordinateurs non classés ailleurs",
        "description": "Spécialistes des bases de données et des réseaux dans des domaines non classés ailleurs.",
        "mots_cles": [
            "spécialiste base données divers", "spécialiste réseau divers",
            "base données", "réseau", "informatique"
        ],
        "mots_exclusifs": [],
        "synonymes": ["expert IT", "consultant infrastructure"],
        "variations": ["spécialiste technique", "architecte technique"]
    },
    
    "2611": {
        "titre": "Avocats",
        "description": "Avocats qui conseillent et défendent des clients en justice.",
        "mots_cles": [
            "avocat", "conseil juridique", "défense", "plaidoirie",
            "tribunal", "procès", "droit", "client", "conseil",
            "rédaction actes", "négociation"
        ],
        "mots_exclusifs": ["avocat", "plaidoirie"],
        "synonymes": ["avocat", "conseil juridique"],
        "variations": ["avocat d'affaires", "avocat pénaliste"]
    },
    
    "2612": {
        "titre": "Magistrats",
        "description": "Magistrats qui rendent la justice en tant que juges ou procureurs.",
        "mots_cles": [
            "magistrat", "juge", "procureur", "tribunal", "cour",
            "justice", "jugement", "audience", "décision", "loi",
            "application droit", "magistrature"
        ],
        "mots_exclusifs": ["magistrat", "juge", "procureur"],
        "synonymes": ["juge", "procureur", "magistrat"],
        "variations": ["président de tribunal", "conseiller à la cour"]
    },
    
    "2619": {
        "titre": "Juristes non classés ailleurs",
        "description": "Juristes exerçant dans divers domaines du droit non classés ailleurs.",
        "mots_cles": [
            "juriste", "conseiller juridique", "juriste entreprise",
            "droit", "conseil", "contrat", "réglementation", "contentieux"
        ],
        "mots_exclusifs": ["juriste"],
        "synonymes": ["conseiller juridique", "juriste d'entreprise"],
        "variations": ["responsable juridique", "legal counsel"]
    },
    
    "2621": {
        "titre": "Archivistes paléographes et conservateurs de musée",
        "description": "Archivistes et conservateurs qui gèrent et préservent les collections de musées et les archives.",
        "mots_cles": [
            "archiviste", "conservateur musée", "paléographe",
            "archive", "musée", "conservation", "patrimoine",
            "collection", "document ancien", "restauration"
        ],
        "mots_exclusifs": ["archiviste", "conservateur musée", "paléographe"],
        "synonymes": ["conservateur du patrimoine", "archiviste"],
        "variations": ["conservateur de musée", "responsable des archives"]
    },
    
    "2622": {
        "titre": "Bibliothécaires, documentalistes et professions assimilées",
        "description": "Bibliothécaires et documentalistes qui gèrent des fonds documentaires et accueillent le public.",
        "mots_cles": [
            "bibliothécaire", "documentaliste", "gestion documentaire",
            "bibliothèque", "document", "classement", "recherche documentaire",
            "accueil public", "médiation culturelle"
        ],
        "mots_exclusifs": ["bibliothécaire", "documentaliste"],
        "synonymes": ["bibliothécaire", "documentaliste"],
        "variations": ["médiateur culturel", "gestionnaire de fonds documentaire"]
    },
    
    "2631": {
        "titre": "Economistes",
        "description": "Économistes qui étudient et analysent les phénomènes économiques.",
        "mots_cles": [
            "économiste", "analyse économique", "prévision économique",
            "économie", "macroéconomie", "microéconomie", "modélisation",
            "politique économique", "étude", "indicateur"
        ],
        "mots_exclusifs": ["économiste"],
        "synonymes": ["économiste", "analyste économique"],
        "variations": ["conseiller économique", "chercheur en économie"]
    },
    
    "2632": {
        "titre": "Sociologues, anthropologues et assimilés",
        "description": "Sociologues et anthropologues qui étudient les sociétés et les comportements humains.",
        "mots_cles": [
            "sociologue", "anthropologue", "ethnologue",
            "société", "culture", "comportement social", "étude terrain",
            "enquête", "analyse sociale", "observation"
        ],
        "mots_exclusifs": ["sociologue", "anthropologue", "ethnologue"],
        "synonymes": ["sociologue", "anthropologue"],
        "variations": ["chercheur en sciences sociales", "ethnologue"]
    },
    
    "2633": {
        "titre": "Philosophes, historiens et spécialistes des sciences politiques",
        "description": "Philosophes, historiens et politologues qui étudient et enseignent leur discipline.",
        "mots_cles": [
            "philosophe", "historien", "politologue",
            "philosophie", "histoire", "science politique", "recherche",
            "analyse", "réflexion", "publication", "enseignement"
        ],
        "mots_exclusifs": ["philosophe", "historien", "politologue"],
        "synonymes": ["historien", "philosophe", "politologue"],
        "variations": ["chercheur en philosophie", "spécialiste sciences politiques"]
    },
    
    "2634": {
        "titre": "Psychologues",
        "description": "Psychologues qui écoutent, accompagnent et soignent les personnes en souffrance psychique.",
        "mots_cles": [
            "psychologue", "psychothérapeute", "psychologie",
            "thérapie", "accompagnement", "écoute", "consultation",
            "bilan psychologique", "santé mentale", "développement personnel"
        ],
        "mots_exclusifs": ["psychologue", "psychothérapeute"],
        "synonymes": ["psychologue", "psychothérapeute"],
        "variations": ["psychologue clinicien", "psychologue du travail"]
    },
    
    "2635": {
        "titre": "Spécialistes du travail social",
        "description": "Travailleurs sociaux qui accompagnent les personnes en difficulté et les aident à s'insérer socialement.",
        "mots_cles": [
            "assistant social", "éducateur spécialisé", "travailleur social",
            "aide sociale", "accompagnement social", "insertion",
            "protection enfance", "handicap", "précarité"
        ],
        "mots_exclusifs": ["assistant social", "éducateur spécialisé"],
        "synonymes": ["travailleur social", "assistant de service social"],
        "variations": ["conseiller en économie sociale", "médiateur social"]
    },
    
    "2636": {
        "titre": "Ministres des cultes",
        "description": "Ministres du culte qui animent des cérémonies religieuses et accompagnent spirituellement les fidèles.",
        "mots_cles": [
            "prêtre", "pasteur", "rabbin", "imam", "ministre culte",
            "religion", "cérémonie", "culte", "spirituel", "accompagnement",
            "prédication", "enseignement religieux"
        ],
        "mots_exclusifs": ["prêtre", "pasteur", "rabbin", "imam"],
        "synonymes": ["prêtre", "pasteur", "imam", "rabbin"],
        "variations": ["aumônier", "guide spirituel"]
    },
    
    "2641": {
        "titre": "Auteurs et autres écrivains",
        "description": "Auteurs et écrivains qui créent des œuvres littéraires.",
        "mots_cles": [
            "auteur", "écrivain", "romancier", "poète", "écriture",
            "livre", "roman", "poésie", "publication", "création littéraire",
            "manuscrit", "édition"
        ],
        "mots_exclusifs": ["auteur", "écrivain", "romancier", "poète"],
        "synonymes": ["écrivain", "romancier", "auteur"],
        "variations": ["nouvelliste", "biographe", "essayiste"]
    },
    
    "2642": {
        "titre": "Journalistes",
        "description": "Journalistes qui recherchent et diffusent l'information dans les médias.",
        "mots_cles": [
            "journaliste", "reporter", "rédacteur", "presse",
            "article", "enquête", "interview", "information", "actualité",
            "média", "rédaction", "reportage"
        ],
        "mots_exclusifs": ["journaliste", "reporter", "rédacteur"],
        "synonymes": ["journaliste", "reporter"],
        "variations": ["grand reporter", "correspondant", "chroniqueur"]
    },
    
    "2643": {
        "titre": "Traducteurs, interprètes et linguistes",
        "description": "Traducteurs et interprètes qui traduisent des textes ou assurent l'interprétation orale entre langues.",
        "mots_cles": [
            "traducteur", "interprète", "linguiste", "traduction",
            "interprétariat", "langue", "langue étrangère", "texte",
            "oral", "simultané", "terminologie"
        ],
        "mots_exclusifs": ["traducteur", "interprète", "linguiste"],
        "synonymes": ["traducteur", "interprète", "linguiste"],
        "variations": ["traducteur technique", "interprète de conférence"]
    },
    
    "2651": {
        "titre": "Artistes plasticiens",
        "description": "Artistes plasticiens qui créent des œuvres d'art visuelles comme des peintures ou sculptures.",
        "mots_cles": [
            "artiste plasticien", "peintre", "sculpteur", "graveur",
            "création artistique", "œuvre d'art", "exposition", "atelier",
            "technique artistique", "toile", "sculpture"
        ],
        "mots_exclusifs": ["artiste plasticien", "peintre", "sculpteur"],
        "synonymes": ["plasticien", "artiste contemporain"],
        "variations": ["peintre", "sculpteur", "graveur"]
    },
    
    "2652": {
        "titre": "Compositeurs, musiciens et chanteurs",
        "description": "Musiciens, chanteurs et compositeurs qui créent et interprètent de la musique.",
        "mots_cles": [
            "musicien", "chanteur", "compositeur", "instrumentiste",
            "musique", "concert", "orchestre", "interprétation",
            "composition", "chant", "mélodie"
        ],
        "mots_exclusifs": ["musicien", "chanteur", "compositeur", "instrumentiste"],
        "synonymes": ["artiste musicien", "interprète"],
        "variations": ["instrumentiste", "chef d'orchestre", "chanteur lyrique"]
    },
    
    "2653": {
        "titre": "Danseurs et chorégraphes",
        "description": "Danseurs et chorégraphes qui créent et interprètent des danses.",
        "mots_cles": [
            "danseur", "danseuse", "chorégraphe", "danse",
            "spectacle", "chorégraphie", "mouvement", "expression corporelle",
            "répétition", "scène", "ballet"
        ],
        "mots_exclusifs": ["danseur", "chorégraphe"],
        "synonymes": ["danseur", "chorégraphe"],
        "variations": ["danseur étoile", "chorégraphe contemporain"]
    },
    
    "2654": {
        "titre": "Metteurs en scène de cinéma, de théâtre et d'autres spectacles",
        "description": "Metteurs en scène et réalisateurs qui dirigent la création de spectacles ou de films.",
        "mots_cles": [
            "metteur scène", "réalisateur", "directeur artistique",
            "théâtre", "cinéma", "spectacle", "direction acteurs",
            "mise scène", "création", "représentation"
        ],
        "mots_exclusifs": ["metteur scène", "réalisateur"],
        "synonymes": ["metteur en scène", "réalisateur"],
        "variations": ["directeur artistique", "chef d'orchestre scénique"]
    },
    
    "2655": {
        "titre": "Acteurs",
        "description": "Acteurs qui interprètent des rôles au théâtre, au cinéma ou à la télévision.",
        "mots_cles": [
            "acteur", "actrice", "comédien", "jeu", "théâtre",
            "cinéma", "télévision", "rôle", "interprétation", "personnage",
            "plateau", "répétition"
        ],
        "mots_exclusifs": ["acteur", "comédien"],
        "synonymes": ["comédien", "artiste dramatique"],
        "variations": ["acteur de cinéma", "comédien de théâtre", "doubleur"]
    },
    
    "2656": {
        "titre": "Annonceurs-présentateurs de radio, de télévision et autres médias",
        "description": "Animateurs et présentateurs qui animent des émissions à la radio ou à la télévision.",
        "mots_cles": [
            "présentateur", "animateur", "annonceur", "radio",
            "télévision", "journal télévisé", "émission", "micro",
            "plateau", "direct", "auditeur", "téléspectateur"
        ],
        "mots_exclusifs": ["présentateur", "animateur", "annonceur"],
        "synonymes": ["présentateur TV", "animateur radio"],
        "variations": ["speaker", "journaliste présentateur", "host"]
    },
    
    "2659": {
        "titre": "Artistes créateurs et exécutants non classés ailleurs",
        "description": "Artistes créateurs et interprètes dans des domaines non classés ailleurs.",
        "mots_cles": [
            "artiste divers", "créateur artistique", "interprète",
            "création", "art", "spectacle", "performance"
        ],
        "mots_exclusifs": [],
        "synonymes": ["artiste", "créateur"],
        "variations": ["performeur", "artiste polyvalent"]
    },
    
    # ============================================
    # CODES 3xxx - PROFESSIONS INTERMÉDIAIRES
    # ============================================
    
    "3111": {
        "titre": "Techniciens des sciences chimiques et physiques",
        "description": "Techniciens qui assistent les scientifiques en réalisant des analyses et des expériences en laboratoire.",
        "mots_cles": [
            "technicien chimie", "technicien physique", "technicien laboratoire",
            "analyse", "mesure", "expérience", "laboratoire", "instrument",
            "chimie", "physique", "prélèvement", "contrôle"
        ],
        "mots_exclusifs": ["technicien chimie", "technicien physique", "technicien laboratoire"],
        "synonymes": ["technicien de laboratoire", "assistant chimiste"],
        "variations": ["laborantin", "technicien d'analyse"]
    },
    
    "3112": {
        "titre": "Techniciens du génie civil",
        "description": "Techniciens qui assistent les ingénieurs civils sur les chantiers et dans les bureaux d'études.",
        "mots_cles": [
            "technicien génie civil", "dessinateur projeteur", "métreur",
            "chantier", "plan", "devis", "métré", "surveillance travaux",
            "construction", "bâtiment", "travaux publics"
        ],
        "mots_exclusifs": ["technicien génie civil", "dessinateur projeteur", "métreur"],
        "synonymes": ["technicien du BTP", "projeteur"],
        "variations": ["technicien d'études bâtiment", "conducteur de travaux junior"]
    },
    
    "3113": {
        "titre": "Techniciens en électricité",
        "description": "Techniciens qui installent et maintiennent des équipements et installations électriques.",
        "mots_cles": [
            "technicien électricien", "électricien", "installation électrique",
            "câblage", "armoire électrique", "tableau", "dépannage",
            "maintenance électrique", "circuit", "disjoncteur"
        ],
        "mots_exclusifs": ["technicien électricien"],
        "synonymes": ["électricien", "installateur électricien"],
        "variations": ["électrotechnicien", "câbleur"]
    },
    
    "3114": {
        "titre": "Techniciens en électronique",
        "description": "Techniciens qui installent, dépannent et maintiennent des équipements électroniques.",
        "mots_cles": [
            "technicien électronique", "réparateur électronique",
            "circuit imprimé", "composant", "carte électronique",
            "dépannage", "maintenance", "oscilloscope", "multimètre"
        ],
        "mots_exclusifs": ["technicien électronique"],
        "synonymes": ["électronicien", "technicien en électronique"],
        "variations": ["réparateur électronique", "technicien SAV"]
    },
    
    "3115": {
        "titre": "Techniciens en construction mécanique",
        "description": "Techniciens qui conçoivent et assurent la maintenance de systèmes mécaniques.",
        "mots_cles": [
            "technicien mécanique", "dessinateur mécanique", "projeteur mécanique",
            "mécanique", "conception", "CAO", "pièce mécanique",
            "assemblage", "maintenance", "machine"
        ],
        "mots_exclusifs": ["technicien mécanique", "dessinateur mécanique"],
        "synonymes": ["mécanicien industriel", "projeteur mécanique"],
        "variations": ["concepteur mécanique", "technicien de maintenance"]
    },
    
    "3116": {
        "titre": "Techniciens en chimie industrielle",
        "description": "Techniciens qui contrôlent et optimisent les procédés de production dans l'industrie chimique.",
        "mots_cles": [
            "technicien chimie industrielle", "technicien procédés",
            "industrie chimique", "production", "contrôle qualité",
            "réaction", "échantillonnage", "analyse", "laboratoire"
        ],
        "mots_exclusifs": ["technicien chimie industrielle"],
        "synonymes": ["technicien de laboratoire industriel"],
        "variations": ["opérateur chimique", "technicien qualité"]
    },
    
    "3117": {
        "titre": "Techniciens des mines, techniciens métallurgistes",
        "description": "Techniciens qui travaillent dans l'exploitation minière et la métallurgie.",
        "mots_cles": [
            "technicien mines", "technicien métallurgie",
            "mine", "carrière", "métallurgie", "extraction",
            "traitement minerai", "fonderie", "contrôle qualité"
        ],
        "mots_exclusifs": ["technicien mines", "technicien métallurgie"],
        "synonymes": ["technicien minier", "métallurgiste"],
        "variations": ["technicien en traitement de minerais"]
    },
    
    "3118": {
        "titre": "Dessinateurs industriels",
        "description": "Dessinateurs qui réalisent des plans techniques pour l'industrie.",
        "mots_cles": [
            "dessinateur industriel", "projeteur", "dessinateur technique",
            "plan", "CAO", "conception", "pièce", "assemblage",
            "cotation", "spécification technique"
        ],
        "mots_exclusifs": ["dessinateur industriel"],
        "synonymes": ["projeteur industriel", "dessinateur technique"],
        "variations": ["concepteur CAO", "technicien dessinateur"]
    },
    
    "3119": {
        "titre": "Techniciens des sciences physiques et techniques non classés ailleurs",
        "description": "Techniciens dans divers domaines scientifiques et techniques non classés ailleurs.",
        "mots_cles": [
            "technicien scientifique", "technicien technique divers",
            "science", "technique", "laboratoire", "mesure"
        ],
        "mots_exclusifs": [],
        "synonymes": ["technicien de laboratoire", "technicien scientifique"],
        "variations": ["assistant technique", "technicien polyvalent"]
    },
    
    "3121": {
        "titre": "Superviseurs, mines",
        "description": "Superviseurs qui encadrent les équipes travaillant dans les mines et carrières.",
        "mots_cles": [
            "superviseur mines", "chef de quart mines", "contremaître mines",
            "mine", "carrière", "supervision", "équipe", "production",
            "sécurité", "exploitation"
        ],
        "mots_exclusifs": ["superviseur mines", "chef de quart mines"],
        "synonymes": ["chef de mine", "contremaître minier"],
        "variations": ["responsable exploitation minière"]
    },
    
    "3122": {
        "titre": "Superviseurs, industries manufacturières",
        "description": "Superviseurs qui encadrent les équipes de production dans l'industrie.",
        "mots_cles": [
            "superviseur production", "chef d'équipe", "contremaître",
            "usine", "atelier", "production", "supervision", "équipe",
            "qualité", "cadence", "fabrication"
        ],
        "mots_exclusifs": ["superviseur production", "chef d'équipe", "contremaître"],
        "synonymes": ["chef d'équipe", "responsable production"],
        "variations": ["leader d'équipe", "team leader industriel"]
    },
    
    "3123": {
        "titre": "Superviseurs, bâtiment",
        "description": "Superviseurs qui encadrent les équipes sur les chantiers de construction.",
        "mots_cles": [
            "superviseur bâtiment", "chef chantier", "contremaître bâtiment",
            "chantier", "construction", "équipe", "supervision",
            "planning", "coordination", "sécurité"
        ],
        "mots_exclusifs": ["superviseur bâtiment", "chef chantier"],
        "synonymes": ["chef de chantier", "conducteur de travaux"],
        "variations": ["responsable de chantier", "coordinateur BTP"]
    },
    
    "3131": {
        "titre": "Conducteurs d'installations de production d'énergie",
        "description": "Opérateurs qui contrôlent et surveillent les installations de production d'énergie.",
        "mots_cles": [
            "conducteur installation", "opérateur centrale", "production énergie",
            "centrale électrique", "énergie", "turbine", "générateur",
            "tableau contrôle", "surveillance", "production"
        ],
        "mots_exclusifs": ["conducteur installation", "opérateur centrale"],
        "synonymes": ["opérateur de centrale", "technicien énergie"],
        "variations": ["conducteur de turbine", "opérateur salle de contrôle"]
    },
    
    "3132": {
        "titre": "Conducteurs d'incinérateurs et d'installations de traitement de l'eau",
        "description": "Opérateurs qui gèrent les installations de traitement de l'eau et d'incinération des déchets.",
        "mots_cles": [
            "opérateur traitement eau", "conducteur incinérateur",
            "traitement eau", "station épuration", "incinération",
            "déchet", "contrôle", "surveillance", "processus"
        ],
        "mots_exclusifs": ["opérateur traitement eau", "conducteur incinérateur"],
        "synonymes": ["opérateur de station d'épuration"],
        "variations": ["technicien traitement des eaux", "conducteur d'usine d'incinération"]
    },
    
    "3133": {
        "titre": "Conducteurs d'installations de traitement chimique",
        "description": "Opérateurs qui contrôlent des installations de traitement chimique.",
        "mots_cles": [
            "opérateur chimique", "conducteur installation chimique",
            "traitement chimique", "réacteur", "mélange", "contrôle",
            "surveillance", "production chimique", "sécurité"
        ],
        "mots_exclusifs": ["opérateur chimique"],
        "synonymes": ["opérateur de production chimique"],
        "variations": ["technicien procédés chimiques"]
    },
    
    "3134": {
        "titre": "Conducteurs d'installations de raffinage de pétrole et de gaz naturel",
        "description": "Opérateurs qui travaillent dans les raffineries de pétrole et de gaz.",
        "mots_cles": [
            "opérateur raffinerie", "conducteur installation raffinage",
            "raffinage", "pétrole", "gaz", "colonne distillation",
            "contrôle", "surveillance", "production"
        ],
        "mots_exclusifs": ["opérateur raffinerie"],
        "synonymes": ["opérateur de raffinerie", "technicien pétrochimie"],
        "variations": ["conducteur d'unité de raffinage"]
    },
    
    "3135": {
        "titre": "Contrôleurs des processus industriels, métallurgie",
        "description": "Opérateurs qui contrôlent les processus de production métallurgique.",
        "mots_cles": [
            "contrôleur processus", "opérateur métallurgie",
            "métallurgie", "processus industriel", "contrôle",
            "surveillance", "régulation", "tableau contrôle"
        ],
        "mots_exclusifs": ["contrôleur processus", "opérateur métallurgie"],
        "synonymes": ["opérateur de processus métallurgique"],
        "variations": ["technicien de contrôle"]
    },
    
    "3139": {
        "titre": "Techniciens, contrôle de processus industriels non classés ailleurs",
        "description": "Techniciens qui contrôlent des processus industriels divers.",
        "mots_cles": [
            "technicien contrôle", "opérateur processus divers",
            "contrôle", "processus", "industrie", "surveillance"
        ],
        "mots_exclusifs": [],
        "synonymes": ["technicien de processus", "opérateur industriel"],
        "variations": ["agent de contrôle", "technicen instrumentation"]
    },
    
    "3141": {
        "titre": "Techniciens des sciences de la vie (à l'exception de la médecine)",
        "description": "Techniciens qui assistent les biologistes dans leurs recherches et analyses.",
        "mots_cles": [
            "technicien biologie", "technicien laboratoire", "biologiste technique",
            "biologie", "laboratoire", "analyse", "échantillon",
            "microscope", "expérience", "recherche"
        ],
        "mots_exclusifs": ["technicien biologie", "biologiste technique"],
        "synonymes": ["technicien de laboratoire de biologie"],
        "variations": ["assistant biologiste", "laborantin"]
    },
    
    "3142": {
        "titre": "Techniciens, agriculture et élevage",
        "description": "Techniciens qui conseillent les agriculteurs et améliorent les pratiques agricoles.",
        "mots_cles": [
            "technicien agricole", "conseiller agricole", "technicien élevage",
            "agriculture", "élevage", "conseil", "exploitation",
            "culture", "bétail", "agronomie"
        ],
        "mots_exclusifs": ["technicien agricole", "conseiller agricole"],
        "synonymes": ["conseiller agricole", "technicien agronome"],
        "variations": ["conseiller d'élevage", "technicien machinisme"]
    },
    
    "3143": {
        "titre": "Techniciens, sylviculture",
        "description": "Techniciens qui gèrent et conseillent sur l'exploitation des forêts.",
        "mots_cles": [
            "technicien forestier", "conseiller forestier",
            "forêt", "sylviculture", "exploitation forestière",
            "reboisement", "gestion forestière", "arbre"
        ],
        "mots_exclusifs": ["technicien forestier", "conseiller forestier"],
        "synonymes": ["technicien forestier"],
        "variations": ["gestionnaire forestier", "expert forestier"]
    },
    
    "3151": {
        "titre": "Officiers mécaniciens de navires",
        "description": "Officiers responsables de la maintenance des moteurs et systèmes mécaniques à bord des navires.",
        "mots_cles": [
            "officier mécanicien", "mécanicien navire", "chef machine",
            "navire", "bateau", "moteur marin", "salle machine",
            "maintenance", "navigation", "équipage"
        ],
        "mots_exclusifs": ["officier mécanicien", "mécanicien navire"],
        "synonymes": ["mécanicien naval", "chef mécanicien"],
        "variations": ["ingénieur mécanicien de la marine"]
    },
    
    "3152": {
        "titre": "Officiers de pont et pilotes",
        "description": "Officiers qui assurent la navigation et la sécurité à bord des navires.",
        "mots_cles": [
            "officier pont", "capitaine", "lieutenant", "pilote maritime",
            "navire", "bateau", "navigation", "pont", "quart",
            "manœuvre", "sécurité maritime"
        ],
        "mots_exclusifs": ["officier pont", "capitaine", "pilote maritime"],
        "synonymes": ["capitaine de navire", "lieutenant de vaisseau"],
        "variations": ["commandant de navire", "second capitaine"]
    },
    
    "3153": {
        "titre": "Pilotes d'avions et assimilés",
        "description": "Pilotes qui conduisent des avions et assurent la sécurité des vols.",
        "mots_cles": [
            "pilote avion", "commandant bord", "copilote",
            "avion", "vol", "aéronef", "cabine pilotage",
            "navigation aérienne", "décollage", "atterrissage"
        ],
        "mots_exclusifs": ["pilote avion", "commandant bord"],
        "synonymes": ["pilote de ligne", "commandant de bord"],
        "variations": ["copilote", "pilote privé"]
    },
    
    "3154": {
        "titre": "Contrôleurs de la circulation aérienne",
        "description": "Contrôleurs qui gèrent le trafic aérien et assurent la sécurité des vols.",
        "mots_cles": [
            "contrôleur aérien", "aiguilleur ciel", "contrôle trafic aérien",
            "tour contrôle", "radar", "trafic aérien", "aéroport",
            "sécurité", "guidage", "décollage", "atterrissage"
        ],
        "mots_exclusifs": ["contrôleur aérien", "aiguilleur ciel"],
        "synonymes": ["contrôleur du trafic aérien", "ATC"],
        "variations": ["contrôleur en route", "contrôleur d'approche"]
    },
    
    "3155": {
        "titre": "Techniciens de la sécurité aérienne",
        "description": "Techniciens qui contrôlent et assurent la sécurité dans le transport aérien.",
        "mots_cles": [
            "technicien sécurité aérienne", "inspecteur sécurité aérienne",
            "sécurité aérienne", "aéroport", "avion", "contrôle",
            "inspection", "réglementation", "sûreté"
        ],
        "mots_exclusifs": ["technicien sécurité aérienne"],
        "synonymes": ["inspecteur sécurité aérienne"],
        "variations": ["agent de sûreté aéroportuaire"]
    },
    
    "3211": {
        "titre": "Techniciens d'appareils électromédicaux",
        "description": "Techniciens qui installent et maintiennent les équipements médicaux.",
        "mots_cles": [
            "technicien biomédical", "technicien appareils médicaux",
            "équipement médical", "maintenance", "réparation",
            "hôpital", "appareil diagnostic", "imagerie médicale"
        ],
        "mots_exclusifs": ["technicien biomédical"],
        "synonymes": ["technicien biomédical", "technicien matériel médical"],
        "variations": ["ingénieur biomédical", "technicien SAV médical"]
    },
    
    "3212": {
        "titre": "Techniciens de laboratoire médical",
        "description": "Techniciens qui réalisent des analyses biologiques en laboratoire médical.",
        "mots_cles": [
            "technicien laboratoire médical", "analyste biomédical",
            "laboratoire médical", "analyse", "sang", "urine",
            "échantillon", "microscope", "résultat"
        ],
        "mots_exclusifs": ["technicien laboratoire médical", "analyste biomédical"],
        "synonymes": ["technicien de laboratoire d'analyses médicales"],
        "variations": ["laborantin médical", "analyste de biologie médicale"]
    },
    
    "3213": {
        "titre": "Techniciens et assistants pharmaciens et préparateurs en pharmacie",
        "description": "Techniciens qui assistent les pharmaciens et préparent les médicaments.",
        "mots_cles": [
            "préparateur pharmacie", "assistant pharmacien",
            "pharmacie", "médicament", "préparation", "dispensation",
            "ordonnance", "officine", "laboratoire"
        ],
        "mots_exclusifs": ["préparateur pharmacie", "assistant pharmacien"],
        "synonymes": ["préparateur en pharmacie"],
        "variations": ["technicien pharmacie", "aide-pharmacien"]
    },
    
    "3214": {
        "titre": "Techniciens de prothèses médicales et dentaires",
        "description": "Techniciens qui fabriquent et réparent des prothèses médicales et dentaires.",
        "mots_cles": [
            "prothésiste dentaire", "technicien prothèse",
            "prothèse", "dentaire", "médical", "laboratoire",
            "fabrication", "réparation", "moule"
        ],
        "mots_exclusifs": ["prothésiste dentaire", "technicien prothèse"],
        "synonymes": ["prothésiste dentaire"],
        "variations": ["technicien dentaire", "prothésiste orthopédique"]
    },
    
    "3221": {
        "titre": "Personnel infirmier (niveau intermédiaire)",
        "description": "Infirmiers qui prodiguent des soins et surveillent l'état des patients.",
        "mots_cles": [
            "infirmier", "infirmière", "soignant", "soins",
            "patient", "hôpital", "clinique", "piqûre",
            "pansement", "surveillance", "traitement"
        ],
        "mots_exclusifs": ["infirmier", "infirmière"],
        "synonymes": ["infirmier", "soignant"],
        "variations": ["infirmier hospitalier", "infirmier libéral"]
    },
    
    "3222": {
        "titre": "Sages-femmes (niveau intermédiaire)",
        "description": "Sages-femmes qui accompagnent les femmes pendant la grossesse et l'accouchement.",
        "mots_cles": [
            "sage-femme", "maïeuticien", "accouchement",
            "grossesse", "naissance", "maternité", "suivi",
            "nouveau-né", "prénatal"
        ],
        "mots_exclusifs": ["sage-femme", "maïeuticien"],
        "synonymes": ["sage-femme"],
        "variations": ["sage-femme hospitalière", "sage-femme libérale"]
    },
    
    "3230": {
        "titre": "Praticiens des médecines traditionnelles et des médecines complémentaires",
        "description": "Pratiquants de médecines traditionnelles et complémentaires.",
        "mots_cles": [
            "praticien médecine traditionnelle", "acupuncteur",
            "homéopathe", "naturopathe", "soin naturel",
            "plante médicinale", "traditionnel"
        ],
        "mots_exclusifs": ["acupuncteur", "homéopathe", "naturopathe"],
        "synonymes": ["thérapeute alternatif"],
        "variations": ["praticien de santé naturelle", "médecin traditionnel"]
    },
    
    "3240": {
        "titre": "Techniciens et assistants vétérinaires",
        "description": "Techniciens qui assistent les vétérinaires dans les soins aux animaux.",
        "mots_cles": [
            "assistant vétérinaire", "technicien vétérinaire",
            "vétérinaire", "animal", "soin animal", "clinique vétérinaire",
            "assistance", "prélèvement"
        ],
        "mots_exclusifs": ["assistant vétérinaire", "technicien vétérinaire"],
        "synonymes": ["auxiliaire vétérinaire"],
        "variations": ["aide vétérinaire", "infirmier vétérinaire"]
    },
    
    "3251": {
        "titre": "Assistants et thérapeutes en médecine dentaire",
        "description": "Assistants qui aident les dentistes et prodiguent des soins dentaires de base.",
        "mots_cles": [
            "assistant dentaire", "hygiéniste dentaire", "thérapeute dentaire",
            "dentiste", "soin dentaire", "assistance", "patient",
            "cabinet dentaire", "stérilisation"
        ],
        "mots_exclusifs": ["assistant dentaire", "hygiéniste dentaire"],
        "synonymes": ["assistant dentaire", "hygiéniste bucco-dentaire"],
        "variations": ["aide-dentiste", "infirmier dentaire"]
    },
    
    "3252": {
        "titre": "Techniciens de dossiers médicaux",
        "description": "Techniciens qui gèrent et classent les dossiers médicaux des patients.",
        "mots_cles": [
            "technicien dossier médical", "archiviste médical",
            "dossier médical", "information santé", "archivage",
            "codage", "confidentialité", "hôpital"
        ],
        "mots_exclusifs": ["technicien dossier médical", "archiviste médical"],
        "synonymes": ["gestionnaire de dossiers médicaux"],
        "variations": ["technicien d'information médicale", "codeur médical"]
    },
    
    "3253": {
        "titre": "Agents de santé communautaire",
        "description": "Agents qui promeuvent la santé et préviennent les maladies dans les communautés.",
        "mots_cles": [
            "agent santé communautaire", "promoteur santé",
            "santé publique", "prévention", "éducation santé",
            "communauté", "vaccination", "sensibilisation"
        ],
        "mots_exclusifs": ["agent santé communautaire", "promoteur santé"],
        "synonymes": ["promoteur de santé", "animateur santé"],
        "variations": ["relais santé", "médiateur santé"]
    },
    
    "3254": {
        "titre": "Opticiens",
        "description": "Opticiens qui confectionnent et vendent des lunettes et lentilles.",
        "mots_cles": [
            "opticien", "lunetier", "verres correcteurs",
            "lunettes", "monture", "verre", "centrage",
            "acuité visuelle", "équipement optique"
        ],
        "mots_exclusifs": ["opticien", "lunetier"],
        "synonymes": ["opticien-lunetier"],
        "variations": ["opticien", "conseiller optique"]
    },
    
    "3255": {
        "titre": "Techniciens et assistants en physiothérapie",
        "description": "Assistants qui aident les physiothérapeutes dans la rééducation des patients.",
        "mots_cles": [
            "assistant kiné", "technicien physiothérapie",
            "rééducation", "massage", "exercice", "patient",
            "mobilisation", "soin"
        ],
        "mots_exclusifs": ["assistant kiné", "technicien physiothérapie"],
        "synonymes": ["aide-kinésithérapeute"],
        "variations": ["assistant en rééducation", "technicien masso-kinésithérapie"]
    },
    
    "3256": {
        "titre": "Assistants médicaux",
        "description": "Assistants qui aident les médecins dans leurs tâches administratives et cliniques.",
        "mots_cles": [
            "assistant médical", "aide médicale",
            "médecin", "consultation", "accueil", "administration",
            "dossier patient", "rendez-vous"
        ],
        "mots_exclusifs": ["assistant médical"],
        "synonymes": ["assistant médical", "secrétaire médical"],
        "variations": ["coordinateur médical", "assistant de consultation"]
    },
    
    "3257": {
        "titre": "Inspecteurs, salubrité de l'environnement et de la santé au travail, et assimilés",
        "description": "Inspecteurs qui contrôlent l'application des normes d'hygiène et de sécurité.",
        "mots_cles": [
            "inspecteur santé", "inspecteur hygiène", "contrôleur sécurité",
            "salubrité", "hygiène", "santé travail", "inspection",
            "contrôle", "normes", "prévention"
        ],
        "mots_exclusifs": ["inspecteur santé", "inspecteur hygiène"],
        "synonymes": ["inspecteur d'hygiène", "contrôleur sécurité"],
        "variations": ["technicien HSE", "préventeur"]
    },
    
    "3258": {
        "titre": "Ambulanciers",
        "description": "Ambulanciers qui transportent les patients et prodiguent les premiers secours.",
        "mots_cles": [
            "ambulancier", "secouriste", "transport sanitaire",
            "ambulance", "urgence", "patient", "premiers secours",
            "transport médicalisé", "SAMU"
        ],
        "mots_exclusifs": ["ambulancier", "secouriste"],
        "synonymes": ["ambulancier", "conducteur ambulancier"],
        "variations": ["auxiliaire ambulancier", "technicien ambulancier"]
    },
    
    "3259": {
        "titre": "Professions intermédiaires de la santé non classées ailleurs",
        "description": "Professionnels de la santé de niveau intermédiaire dans des domaines divers.",
        "mots_cles": [
            "professionnel santé intermédiaire", "paramédical divers",
            "santé", "soin", "technicien santé"
        ],
        "mots_exclusifs": [],
        "synonymes": ["technicien de santé", "professionnel paramédical"],
        "variations": ["auxiliaire de santé", "technicien médico-social"]
    },
    
    "3311": {
        "titre": "Courtiers en valeurs et cambistes",
        "description": "Courtiers qui achètent et vendent des valeurs financières pour le compte de clients.",
        "mots_cles": [
            "courtier", "cambiste", "trader",
            "bourse", "marché financier", "action", "devise",
            "transaction", "investissement", "portefeuille"
        ],
        "mots_exclusifs": ["courtier", "cambiste", "trader"],
        "synonymes": ["trader", "opérateur de marché"],
        "variations": ["broker", "négociateur en bourse"]
    },
    
    "3312": {
        "titre": "Responsables des prêts",
        "description": "Responsables qui évaluent et approuvent les demandes de prêt.",
        "mots_cles": [
            "responsable prêt", "agent crédit", "analyste crédit",
            "prêt", "crédit", "banque", "financement",
            "analyse risque", "demande", "décision"
        ],
        "mots_exclusifs": ["responsable prêt", "agent crédit"],
        "synonymes": ["analyste crédit", "chargé de financement"],
        "variations": ["gestionnaire crédit", "conseiller en financement"]
    },
    
    "3313": {
        "titre": "Professions intermédiaires de la comptabilité",
        "description": "Techniciens qui assistent les cadres comptables dans les travaux comptables.",
        "mots_cles": [
            "comptable intermédiaire", "aide-comptable", "technicien comptable",
            "comptabilité", "écriture", "facture", "déclaration",
            "TVA", "bilan", "compte"
        ],
        "mots_exclusifs": ["aide-comptable", "technicien comptable"],
        "synonymes": ["aide-comptable", "collaborateur comptable"],
        "variations": ["assistant comptable", "gestionnaire comptable"]
    },
    
    "3314": {
        "titre": "Professions intermédiaires de la statistique, des mathématiques et assimilées",
        "description": "Techniciens qui assistent les statisticiens dans la collecte et l'analyse de données.",
        "mots_cles": [
            "technicien statistique", "assistant statisticien",
            "statistique", "donnée", "enquête", "sondage",
            "analyse", "tableau", "graphique"
        ],
        "mots_exclusifs": ["technicien statistique", "assistant statisticien"],
        "synonymes": ["technicien en statistiques", "analyste de données junior"],
        "variations": ["chargé d'études statistiques", "data analyst"]
    },
    
    "3315": {
        "titre": "Commissaires-priseurs et autres experts en évaluation",
        "description": "Experts qui estiment la valeur d'objets et organisent des ventes aux enchères.",
        "mots_cles": [
            "commissaire priseur", "expert évaluation",
            "vente aux enchères", "estimation", "valeur",
            "objet", "œuvre art", "expertise"
        ],
        "mots_exclusifs": ["commissaire priseur", "expert évaluation"],
        "synonymes": ["commissaire-priseur", "expert"],
        "variations": ["estimateur", "clerk"]
    },
    
    "3321": {
        "titre": "Agents d'assurances",
        "description": "Agents qui vendent des contrats d'assurance et conseillent les clients.",
        "mots_cles": [
            "agent assurance", "courtier assurance", "conseiller assurance",
            "assurance", "contrat", "client", "prospection",
            "sinistre", "garantie", "prime"
        ],
        "mots_exclusifs": ["agent assurance", "courtier assurance"],
        "synonymes": ["conseiller en assurances", "agent général"],
        "variations": ["chargé de clientèle assurance", "producteur"]
    },
    
    "3322": {
        "titre": "Représentants et techniciens commerciaux",
        "description": "Représentants qui visitent les clients pour vendre des produits ou services.",
        "mots_cles": [
            "représentant commercial", "technico-commercial", "attaché commercial",
            "vente", "prospection", "client", "négociation",
            "terrain", "démonstration", "argumentaire"
        ],
        "mots_exclusifs": ["représentant commercial", "technico-commercial"],
        "synonymes": ["commercial terrain", "délégué commercial"],
        "variations": ["ingénieur commercial", "chargé d'affaires"]
    },
    
    "3323": {
        "titre": "Acheteurs",
        "description": "Acheteurs qui sélectionnent les fournisseurs et négocient les achats pour une organisation.",
        "mots_cles": [
            "acheteur", "responsable achats",
            "achat", "fournisseur", "négociation", "approvisionnement",
            "commande", "contrat", "sourcing", "prix"
        ],
        "mots_exclusifs": ["acheteur", "responsable achats"],
        "synonymes": ["acheteur", "responsable des achats"],
        "variations": ["category manager", "buyer"]
    },
    
    "3324": {
        "titre": "Courtiers en marchandises",
        "description": "Courtiers qui négocient l'achat et la vente de marchandises et matières premières.",
        "mots_cles": [
            "courtier marchandises", "négociant",
            "marchandise", "matière première", "négoce",
            "achat", "vente", "transaction", "contrat"
        ],
        "mots_exclusifs": ["courtier marchandises", "négociant"],
        "synonymes": ["négociant", "trader commodities"],
        "variations": ["broker en matières premières"]
    },
    
    "3331": {
        "titre": "Agents concessionnaires",
        "description": "Agents qui gèrent des concessions ou des franchises commerciales.",
        "mots_cles": [
            "agent concessionnaire", "concessionnaire",
            "concession", "franchise", "vente", "représentation",
            "contrat", "client", "service"
        ],
        "mots_exclusifs": ["agent concessionnaire", "concessionnaire"],
        "synonymes": ["concessionnaire", "franchisé"],
        "variations": ["responsable de concession", "gérant de franchise"]
    },
    
    "3332": {
        "titre": "Organisateurs de conférences et d'événements",
        "description": "Organisateurs qui planifient et coordonnent des événements et conférences.",
        "mots_cles": [
            "organisateur événementiel", "organisateur conférence",
            "événement", "conférence", "séminaire", "organisation",
            "planning", "logistique", "prestataire"
        ],
        "mots_exclusifs": ["organisateur événementiel", "organisateur conférence"],
        "synonymes": ["organisateur d'événements", "event planner"],
        "variations": ["coordinateur événementiel", "chargé de communication événementielle"]
    },
    
    "3333": {
        "titre": "Agents d'emploi et de recrutement de main-d'œuvre",
        "description": "Agents qui recrutent du personnel pour le compte d'entreprises.",
        "mots_cles": [
            "agent recrutement", "consultant recrutement", "chasseur têtes",
            "recrutement", "emploi", "candidat", "sélection",
            "entretien", "compétence", "offre emploi"
        ],
        "mots_exclusifs": ["agent recrutement", "consultant recrutement"],
        "synonymes": ["consultant en recrutement", "recruteur"],
        "variations": ["chargé de recrutement", "headhunter"]
    },
    
    "3334": {
        "titre": "Agents immobiliers",
        "description": "Agents qui facilitent les transactions immobilières entre vendeurs et acheteurs.",
        "mots_cles": [
            "agent immobilier", "négociateur immobilier",
            "immobilier", "vente", "location", "bien",
            "client", "visite", "mandat", "transaction"
        ],
        "mots_exclusifs": ["agent immobilier", "négociateur immobilier"],
        "synonymes": ["conseiller immobilier", "négociateur"],
        "variations": ["agent commercial immobilier", "mandataire"]
    },
    
    "3339": {
        "titre": "Agents de services commerciaux non classés ailleurs",
        "description": "Agents commerciaux dans divers domaines de services.",
        "mots_cles": [
            "agent commercial divers", "chargé clientèle",
            "commerce", "service", "client", "vente"
        ],
        "mots_exclusifs": [],
        "synonymes": ["commercial", "chargé de clientèle"],
        "variations": ["conseiller commercial", "responsable clientèle"]
    },
    
    "3341": {
        "titre": "Superviseurs, travail de bureau",
        "description": "Superviseurs qui encadrent le personnel administratif dans les bureaux.",
        "mots_cles": [
            "superviseur bureau", "responsable administratif",
            "encadrement", "équipe", "bureau", "administration",
            "organisation", "planning", "tâches"
        ],
        "mots_exclusifs": ["superviseur bureau", "responsable administratif"],
        "synonymes": ["responsable administratif", "team leader bureau"],
        "variations": ["coordinateur administratif", "chef de service"]
    },
    
    "3342": {
        "titre": "Secrétaires, services juridiques",
        "description": "Secrétaires spécialisés dans le domaine juridique.",
        "mots_cles": [
            "secrétaire juridique", "assistant juridique",
            "droit", "cabinet avocat", "document juridique",
            "contrat", "courrier", "dossier", "audience"
        ],
        "mots_exclusifs": ["secrétaire juridique", "assistant juridique"],
        "synonymes": ["assistant juridique", "secrétaire d'avocat"],
        "variations": ["assistant de cabinet d'avocats", "legal secretary"]
    },
    
    "3343": {
        "titre": "Secrétaires d'administration et secrétaires exécutifs",
        "description": "Secrétaires qui assistent les cadres et dirigeants dans leurs tâches.",
        "mots_cles": [
            "secrétaire administration", "assistant direction", "secrétaire exécutif",
            "direction", "agenda", "courrier", "organisation",
            "réunion", "compte-rendu", "dossier"
        ],
        "mots_exclusifs": ["assistant direction", "secrétaire exécutif"],
        "synonymes": ["assistant de direction", "secrétaire de direction"],
        "variations": ["assistant exécutif", "personal assistant"]
    },
    
    "3344": {
        "titre": "Secrétaires médicaux/ales",
        "description": "Secrétaires spécialisés dans le domaine médical.",
        "mots_cles": [
            "secrétaire médical", "assistant médical administratif",
            "cabinet médical", "hôpital", "rendez-vous",
            "dossier patient", "facturation", "accueil"
        ],
        "mots_exclusifs": ["secrétaire médical"],
        "synonymes": ["assistant médical administratif", "secrétaire hospitalier"],
        "variations": ["agent d'accueil médical", "coordinateur médical"]
    },
    
    "3351": {
        "titre": "Inspecteurs des douanes et des frontières",
        "description": "Inspecteurs qui contrôlent les marchandises aux frontières et appliquent la réglementation douanière.",
        "mots_cles": [
            "inspecteur douanes", "agent douanier",
            "douane", "frontière", "contrôle", "marchandise",
            "importation", "exportation", "fiscalité"
        ],
        "mots_exclusifs": ["inspecteur douanes", "agent douanier"],
        "synonymes": ["douanier", "officier des douanes"],
        "variations": ["contrôleur des douanes", "agent des douanes"]
    },
    
    "3352": {
        "titre": "Contrôleurs des impôts",
        "description": "Contrôleurs qui vérifient les déclarations fiscales et contrôlent les contribuables.",
        "mots_cles": [
            "contrôleur impôts", "inspecteur fiscal",
            "impôt", "fiscalité", "déclaration", "contrôle",
            "vérification", "redressement", "administration fiscale"
        ],
        "mots_exclusifs": ["contrôleur impôts", "inspecteur fiscal"],
        "synonymes": ["inspecteur des impôts", "contrôleur fiscal"],
        "variations": ["agent des impôts", "vérificateur fiscal"]
    },
    
    "3353": {
        "titre": "Agents des services publics accordant des prestations sociales",
        "description": "Agents qui instruisent les demandes et versent les prestations sociales.",
        "mots_cles": [
            "agent prestations sociales", "conseiller CAF",
            "prestations sociales", "allocations", "sécurité sociale",
            "dossier", "droits", "versement", "bénéficiaire"
        ],
        "mots_exclusifs": ["agent prestations sociales"],
        "synonymes": ["agent de la CAF", "conseiller en prestations"],
        "variations": ["gestionnaire de prestations", "chargé d'accueil social"]
    },
    
    "3354": {
        "titre": "Agents des services publics accordant des permis et des licences",
        "description": "Agents qui instruisent les demandes et délivrent des permis et licences.",
        "mots_cles": [
            "agent administration", "instructeur permis",
            "permis", "licence", "autorisation", "dossier",
            "instruction", "délivrance", "réglementation"
        ],
        "mots_exclusifs": ["instructeur permis"],
        "synonymes": ["instructeur de dossiers", "agent instructeur"],
        "variations": ["chargé d'instruction", "gestionnaire de titres"]
    },
    
    "3355": {
        "titre": "Inspecteurs et enquêteurs de police",
        "description": "Policiers qui mènent des enquêtes judiciaires.",
        "mots_cles": [
            "inspecteur police", "enquêteur", "officier police judiciaire",
            "police", "enquête", "investigation", "criminel",
            "preuve", "interrogatoire", "filature"
        ],
        "mots_exclusifs": ["inspecteur police", "enquêteur"],
        "synonymes": ["enquêteur de police", "officier de police judiciaire"],
        "variations": ["inspecteur de police", "lieutenant de police"]
    },
    
    "3359": {
        "titre": "Professions intermédiaires de l'application de la loi et assimilées non classées ailleurs",
        "description": "Professionnels de l'application de la loi dans des domaines non classés ailleurs.",
        "mots_cles": [
            "agent application loi", "officier sécurité publique",
            "loi", "sécurité", "application", "contrôle"
        ],
        "mots_exclusifs": [],
        "synonymes": ["agent de la force publique"],
        "variations": ["fonctionnaire de police", "agent de sécurité publique"]
    },
    
    "3411": {
        "titre": "Professions juridiques intermédiaires et assimilées",
        "description": "Techniciens qui assistent les professionnels du droit.",
        "mots_cles": [
            "assistant juridique", "technicien juridique",
            "droit", "cabinet", "document", "dossier",
            "recherche juridique", "rédaction"
        ],
        "mots_exclusifs": ["assistant juridique", "technicien juridique"],
        "synonymes": ["assistant juridique", "collaborateur juridique"],
        "variations": ["clerc", "parajuriste"]
    },
    
    "3412": {
        "titre": "Professions intermédiaires du travail social",
        "description": "Professionnels qui mettent en œuvre des actions d'aide et d'insertion sociale.",
        "mots_cles": [
            "conseiller insertion", "animateur social", "technicien intervention sociale",
            "travail social", "accompagnement", "insertion",
            "aide", "public", "action sociale"
        ],
        "mots_exclusifs": ["conseiller insertion", "animateur social"],
        "synonymes": ["animateur socio-éducatif", "conseiller en insertion"],
        "variations": ["médiateur social", "coordinateur social"]
    },
    
    "3413": {
        "titre": "Professions intermédiaires des religions",
        "description": "Auxiliaires et animateurs dans le domaine religieux.",
        "mots_cles": [
            "catéchiste", "animateur pastoral", "auxiliaire culte",
            "religion", "culte", "animation", "communauté",
            "enseignement religieux", "préparation"
        ],
        "mots_exclusifs": ["catéchiste", "animateur pastoral"],
        "synonymes": ["animateur religieux", "catéchiste"],
        "variations": ["diacre", "laïc consacré"]
    },
    
    "3421": {
        "titre": "Athlètes et sportifs de compétition",
        "description": "Sportifs professionnels qui participent à des compétitions.",
        "mots_cles": [
            "sportif", "athlète", "compétiteur",
            "sport", "compétition", "entraînement", "performance",
            "jeux", "championnat", "médaille"
        ],
        "mots_exclusifs": ["athlète", "sportif professionnel"],
        "synonymes": ["sportif de haut niveau", "athlète"],
        "variations": ["champion", "joueur professionnel"]
    },
    
    "3422": {
        "titre": "Entraîneurs sportifs et arbitres de sport",
        "description": "Entraîneurs qui préparent les sportifs et arbitres qui veillent au respect des règles.",
        "mots_cles": [
            "entraîneur", "coach", "arbitre",
            "sport", "entraînement", "équipe", "règle",
            "compétition", "arbitrage", "encadrement"
        ],
        "mots_exclusifs": ["entraîneur", "coach", "arbitre"],
        "synonymes": ["coach sportif", "arbitre"],
        "variations": ["préparateur physique", "juge sportif"]
    },
    
    "3423": {
        "titre": "Instructeurs et animateurs de programmes, loisirs et activités de remise en forme",
        "description": "Animateurs qui encadrent des activités sportives et de loisirs.",
        "mots_cles": [
            "animateur sportif", "instructeur fitness", "coach sportif",
            "loisir", "remise forme", "activité", "animation",
            "gymnase", "cours collectif", "bien-être"
        ],
        "mots_exclusifs": ["animateur sportif", "instructeur fitness"],
        "synonymes": ["coach sportif", "animateur de loisirs"],
        "variations": ["professeur de fitness", "éducateur sportif"]
    },
    
    "3431": {
        "titre": "Photographes",
        "description": "Photographes qui prennent des photos pour divers usages.",
        "mots_cles": [
            "photographe", "photographie", "photo",
            "appareil photo", "prise vue", "studio",
            "reportage", "portrait", "tirage", "retouche"
        ],
        "mots_exclusifs": ["photographe"],
        "synonymes": ["photographe", "reporter-photographe"],
        "variations": ["portraitiste", "photographe de studio"]
    },
    
    "3432": {
        "titre": "Décorateurs et designers d'intérieurs",
        "description": "Décorateurs qui conçoivent et aménagent des espaces intérieurs.",
        "mots_cles": [
            "décorateur", "designer intérieur", "architecte intérieur",
            "décoration", "intérieur", "aménagement", "espace",
            "style", "couleur", "mobilier", "agencement"
        ],
        "mots_exclusifs": ["décorateur", "designer intérieur"],
        "synonymes": ["architecte d'intérieur", "décorateur"],
        "variations": ["home stager", "conseiller en décoration"]
    },
    
    "3433": {
        "titre": "Techniciens de galeries d'art, de musées et de bibliothèques",
        "description": "Techniciens qui assurent la conservation et la présentation des œuvres.",
        "mots_cles": [
            "technicien musée", "technicien bibliothèque", "régisseur œuvre",
            "musée", "galerie art", "bibliothèque", "conservation",
            "exposition", "accrochage", "inventaire"
        ],
        "mots_exclusifs": ["technicien musée", "régisseur œuvre"],
        "synonymes": ["régisseur d'œuvres", "technicien de musée"],
        "variations": ["installateur d'exposition", "préparateur"]
    },
    
    "3434": {
        "titre": "Chefs cuisiniers",
        "description": "Chefs qui dirigent une brigade de cuisine et créent des plats.",
        "mots_cles": [
            "chef cuisinier", "chef de cuisine", "grand chef",
            "cuisine", "restaurant", "carte", "brigade",
            "création culinaire", "management cuisine", "étoile"
        ],
        "mots_exclusifs": ["chef cuisinier", "chef de cuisine"],
        "synonymes": ["chef de cuisine", "grand chef"],
        "variations": ["chef exécutif", "chef étoilé"]
    },
    
    "3435": {
        "titre": "Autres professions intermédiaires de la culture et de la création artistique",
        "description": "Professionnels techniques dans les domaines culturels et artistiques.",
        "mots_cles": [
            "technicien culture", "assistant artistique",
            "culture", "art", "création", "production",
            "technique", "spectacle"
        ],
        "mots_exclusifs": [],
        "synonymes": ["technicien du spectacle", "régisseur"],
        "variations": ["coordinateur culturel", "chargé de production"]
    },
    
    "3511": {
        "titre": "Techniciens des technologies de l'information et des communications, opérations",
        "description": "Techniciens qui assurent l'exploitation et la maintenance des systèmes informatiques.",
        "mots_cles": [
            "technicien informatique", "technicien système", "technicien exploitation",
            "informatique", "système", "exploitation", "maintenance",
            "serveur", "réseau", "dépannage", "installation"
        ],
        "mots_exclusifs": ["technicien système", "technicien exploitation"],
        "synonymes": ["technicien informatique", "exploitant informatique"],
        "variations": ["technicien de maintenance IT", "opérateur système"]
    },
    
    "3512": {
        "titre": "Techniciens des technologies de l'information et des communications, soutien aux utilisateurs",
        "description": "Techniciens qui assistent les utilisateurs en cas de problèmes informatiques.",
        "mots_cles": [
            "technicien support", "helpdesk", "assistance utilisateur",
            "support", "dépannage", "aide", "utilisateur",
            "incident", "résolution problème", "hotline"
        ],
        "mots_exclusifs": ["technicien support", "helpdesk"],
        "synonymes": ["support informatique", "helpdesk"],
        "variations": ["technicien SAV", "assistance technique"]
    },
    
    "3513": {
        "titre": "Techniciens, réseaux et systèmes d'ordinateurs",
        "description": "Techniciens qui installent et maintiennent les réseaux informatiques.",
        "mots_cles": [
            "technicien réseau", "administrateur réseau",
            "réseau", "système", "serveur", "connectivité",
            "sécurité", "installation", "maintenance"
        ],
        "mots_exclusifs": ["technicien réseau"],
        "synonymes": ["administrateur réseau junior", "technicien télécoms"],
        "variations": ["installateur réseau", "câbleur"]
    },
    
    "3514": {
        "titre": "Techniciens de l'Internet",
        "description": "Techniciens qui gèrent les aspects techniques des sites internet.",
        "mots_cles": [
            "technicien web", "webmaster", "intégrateur web",
            "internet", "site web", "hébergement", "maintenance",
            "mise en ligne", "contenu", "technique"
        ],
        "mots_exclusifs": ["technicien web", "webmaster"],
        "synonymes": ["webmaster", "intégrateur web"],
        "variations": ["développeur web", "technicien CMS"]
    },
    
    "3521": {
        "titre": "Techniciens de radio-télévision et d'enregistrement audio-visuel",
        "description": "Techniciens qui assurent la partie technique des productions audiovisuelles.",
        "mots_cles": [
            "technicien audiovisuel", "technicien son", "technicien image",
            "radio", "télévision", "enregistrement", "son",
            "image", "montage", "régie", "matériel"
        ],
        "mots_exclusifs": ["technicien audiovisuel", "technicien son", "technicien image"],
        "synonymes": ["technicien du son", "cameraman", "ingénieur du son"],
        "variations": ["régisseur audiovisuel", "monteur"]
    },
    
    "3522": {
        "titre": "Techniciens de télécommunications",
        "description": "Techniciens qui installent et maintiennent les équipements de télécommunications.",
        "mots_cles": [
            "technicien télécoms", "installateur télécom",
            "télécommunications", "ligne", "antenne", "réseau",
            "fibre optique", "installation", "dépannage"
        ],
        "mots_exclusifs": ["technicien télécoms", "installateur télécom"],
        "synonymes": ["installateur de réseaux", "technicien fibre"],
        "variations": ["technicien cuivre", "câbleur"]
    },
    
    # ============================================
    # CODES 4xxx - EMPLOYÉS DE BUREAU
    # ============================================
    
    "4110": {
        "titre": "Employés de bureau, fonctions générales",
        "description": "Employés qui effectuent diverses tâches administratives dans un bureau.",
        "mots_cles": [
            "employé bureau", "agent administratif", "commis administratif",
            "bureau", "administration", "classement", "archivage",
            "courrier", "accueil", "standard", "tâches diverses"
        ],
        "mots_exclusifs": [],
        "synonymes": ["agent administratif", "employé de bureau"],
        "variations": ["commis de bureau", "préposé administratif"]
    },
    
    "4120": {
        "titre": "Secrétaires (fonctions générales)",
        "description": "Secrétaires qui assurent le secrétariat général d'un service.",
        "mots_cles": [
            "secrétaire", "assistante", "secrétariat",
            "courrier", "agenda", "accueil", "standard",
            "classement", "rédaction", "organisation"
        ],
        "mots_exclusifs": ["secrétaire", "assistante"],
        "synonymes": ["secrétaire", "assistant(e) de bureau"],
        "variations": ["secrétaire polyvalent", "agent de secrétariat"]
    },
    
    "4131": {
        "titre": "Dactylographes et opérateurs de traitement de texte",
        "description": "Opérateurs qui saisissent et mettent en forme des documents texte.",
        "mots_cles": [
            "dactylo", "opérateur traitement texte", "tapeur",
            "frappe", "texte", "document", "traitement texte",
            "saisie", "clavier", "mise page"
        ],
        "mots_exclusifs": ["dactylo", "opérateur traitement texte"],
        "synonymes": ["dactylographe", "opérateur de saisie"],
        "variations": ["tapeur", "secrétaire de frappe"]
    },
    
    "4132": {
        "titre": "Opérateurs sur clavier numérique",
        "description": "Opérateurs qui saisissent des données sur ordinateur.",
        "mots_cles": [
            "opérateur saisie", "saisiste", "data entry",
            "saisie", "donnée", "numérique", "clavier",
            "information", "enregistrement", "base données"
        ],
        "mots_exclusifs": ["opérateur saisie", "saisiste", "data entry"],
        "synonymes": ["opérateur de saisie", "data entry"],
        "variations": ["technicien de saisie", "codeur"]
    },
    
    "4211": {
        "titre": "Guichetiers de banque et assimilés",
        "description": "Employés de banque qui accueillent les clients et effectuent des opérations courantes.",
        "mots_cles": [
            "guichetier", "caissier banque", "chargé clientèle banque",
            "banque", "guichet", "client", "opérations",
            "espèces", "chèque", "compte", "conseil"
        ],
        "mots_exclusifs": ["guichetier", "caissier banque"],
        "synonymes": ["guichetier de banque", "caissier bancaire"],
        "variations": ["chargé d'accueil bancaire", "employé de banque"]
    },
    
    "4212": {
        "titre": "Croupiers et assimilés dans le secteur des jeux de hasard",
        "description": "Employés qui animent les jeux de hasard dans les casinos.",
        "mots_cles": [
            "croupier", "employé casino", "jeux hasard",
            "casino", "jeu", "table jeu", "roulette",
            "cartes", "mise", "gain", "surveillance"
        ],
        "mots_exclusifs": ["croupier"],
        "synonymes": ["croupier", "chef de table"],
        "variations": ["tailleur", "donneur"]
    },
    
    "4213": {
        "titre": "Prêteurs sur gages et bailleurs de fonds",
        "description": "Personnes qui accordent des prêts contre dépôt d'objets de valeur.",
        "mots_cles": [
            "prêteur sur gages", "mont-de-piété", "bailleur fonds",
            "prêt", "gage", "objet", "valeur", "financement"
        ],
        "mots_exclusifs": ["prêteur sur gages", "mont-de-piété"],
        "synonymes": ["prêteur sur gages"],
        "variations": ["créancier", "usurier"]
    },
    
    "4214": {
        "titre": "Encaisseurs et assimilés",
        "description": "Employés qui recouvrent les paiements et les dettes.",
        "mots_cles": [
            "encaisseur", "percepteur", "collecteur fonds",
            "recouvrement", "paiement", "facture", "client",
            "dette", "encaissement", "relance"
        ],
        "mots_exclusifs": ["encaisseur", "percepteur"],
        "synonymes": ["agent de recouvrement", "collecteur"],
        "variations": ["percepteur", "contrôleur de paiement"]
    },
    
    "4221": {
        "titre": "Consultants et employés d'agence de voyages",
        "description": "Employés qui conseillent les clients et organisent leurs voyages.",
        "mots_cles": [
            "conseiller voyages", "agent voyages", "employé agence voyages",
            "voyage", "séjour", "billet", "réservation",
            "client", "conseil", "destination", "tourisme"
        ],
        "mots_exclusifs": ["conseiller voyages", "agent voyages"],
        "synonymes": ["agent de voyages", "conseiller en voyages"],
        "variations": ["chargé de réservation", "conseiller tourisme"]
    },
    
    "4222": {
        "titre": "Employés de centre d'appel",
        "description": "Employés qui répondent aux appels téléphoniques des clients.",
        "mots_cles": [
            "téléconseiller", "chargé clientèle", "opérateur centre appels",
            "centre appels", "téléphone", "client", "assistance",
            "information", "commande", "réclamation", "hotline"
        ],
        "mots_exclusifs": ["téléconseiller", "opérateur centre appels"],
        "synonymes": ["téléconseiller", "conseiller client à distance"],
        "variations": ["hotliner", "assistant téléphonique"]
    },
    
    "4223": {
        "titre": "Téléphonistes-standardistes",
        "description": "Employés qui gèrent le standard téléphonique d'une organisation.",
        "mots_cles": [
            "standardiste", "téléphoniste", "opérateur standard",
            "standard", "téléphone", "appel", "aiguillage",
            "accueil téléphonique", "transfert", "message"
        ],
        "mots_exclusifs": ["standardiste", "téléphoniste"],
        "synonymes": ["standardiste", "téléphoniste"],
        "variations": ["opérateur de standard", "agent de commutation"]
    },
    
    "4224": {
        "titre": "Réceptionnistes, hôtellerie",
        "description": "Réceptionnistes qui accueillent les clients dans les hôtels.",
        "mots_cles": [
            "réceptionniste hôtel", "employé accueil hôtel",
            "hôtel", "réception", "accueil", "client",
            "réservation", "enregistrement", "départ", "bagage"
        ],
        "mots_exclusifs": ["réceptionniste hôtel", "employé accueil hôtel"],
        "synonymes": ["réceptionniste d'hôtel", "front desk"],
        "variations": ["night auditor", "chef de réception"]
    },
    
    "4225": {
        "titre": "Employés, service d'information",
        "description": "Employés qui renseignent le public dans les services d'information.",
        "mots_cles": [
            "agent information", "employé accueil", "hôte information",
            "information", "accueil", "renseignement", "public",
            "orientation", "documentation", "guichet"
        ],
        "mots_exclusifs": ["agent information", "hôte information"],
        "synonymes": ["agent d'accueil", "hôte d'information"],
        "variations": ["conseiller en information", "documentaliste accueil"]
    },
    
    "4226": {
        "titre": "Réceptionnistes (fonctions générales)",
        "description": "Réceptionnistes qui accueillent les visiteurs dans les entreprises.",
        "mots_cles": [
            "réceptionniste", "hôtesse accueil", "agent accueil",
            "accueil", "visiteur", "standard", "rendez-vous",
            "bureau", "entreprise", "premier contact"
        ],
        "mots_exclusifs": ["réceptionniste", "hôtesse accueil"],
        "synonymes": ["agent d'accueil", "hôte d'accueil"],
        "variations": ["hôtesse de bureau", "préposé à l'accueil"]
    },
    
    "4227": {
        "titre": "Intervieweurs, enquêtes et études de marché",
        "description": "Enquêteurs qui recueillent des informations par questionnaires et interviews.",
        "mots_cles": [
            "enquêteur", "intervieweur", "sondeur",
            "enquête", "sondage", "questionnaire", "étude marché",
            "interview", "opinion", "recueil données"
        ],
        "mots_exclusifs": ["enquêteur", "intervieweur"],
        "synonymes": ["enquêteur", "sondeur"],
        "variations": ["chargé d'études", "enquêteur terrain"]
    },
    
    "4229": {
        "titre": "Employés chargés d'informer la clientèle non classés ailleurs",
        "description": "Employés qui informent la clientèle dans divers contextes.",
        "mots_cles": [
            "agent information clientèle", "chargé information",
            "clientèle", "information", "renseignement", "accueil",
            "service client", "conseil"
        ],
        "mots_exclusifs": [],
        "synonymes": ["conseiller clientèle", "agent de relation client"],
        "variations": ["chargé d'information", "conseiller en boutique"]
    },
    
    "4311": {
        "titre": "Aides comptables et teneurs de livres",
        "description": "Aides qui assistent les comptables dans les travaux d'écriture comptable.",
        "mots_cles": [
            "aide comptable", "teneur livres", "auxiliaire comptable",
            "comptabilité", "écriture", "facture", "enregistrement",
            "compte", "saisie", "document comptable"
        ],
        "mots_exclusifs": ["aide comptable", "teneur livres"],
        "synonymes": ["aide-comptable", "auxiliaire comptable"],
        "variations": ["commis comptable", "assistant comptable"]
    },
    
    "4312": {
        "titre": "Employés de services statistiques ou financiers",
        "description": "Employés qui aident à la préparation de données statistiques ou financières.",
        "mots_cles": [
            "employé statistique", "assistant financier",
            "statistique", "finance", "donnée", "tableau",
            "calcul", "rapport", "analyse simple"
        ],
        "mots_exclusifs": ["employé statistique", "assistant financier"],
        "synonymes": ["assistant statisticien", "aide-financier"],
        "variations": ["gestionnaire de données", "technicien financier"]
    },
    
    "4313": {
        "titre": "Commis, service de paie",
        "description": "Employés qui préparent et gèrent les paies des salariés.",
        "mots_cles": [
            "employé paie", "gestionnaire paie", "commis paie",
            "paie", "salaire", "bulletin", "déclaration",
            "cotisation", "heure", "absence"
        ],
        "mots_exclusifs": ["employé paie", "gestionnaire paie"],
        "synonymes": ["gestionnaire de paie", "technicien paie"],
        "variations": ["chargé de paie", "préparateur paie"]
    },
    
    "4321": {
        "titre": "Employés du service des stocks",
        "description": "Employés qui gèrent les stocks et les inventaires.",
        "mots_cles": [
            "employé stocks", "gestionnaire stock", "magasinier",
            "stock", "inventaire", "entrée", "sortie",
            "commande", "réception", "expédition", "réserve"
        ],
        "mots_exclusifs": ["employé stocks", "gestionnaire stock"],
        "synonymes": ["gestionnaire de stock", "magasinier"],
        "variations": ["cariste", "agent de quai"]
    },
    
    "4322": {
        "titre": "Employés du service d'ordonnancement de la production",
        "description": "Employés qui planifient et coordonnent les ordres de fabrication.",
        "mots_cles": [
            "ordonnanceur", "planificateur production",
            "production", "planning", "ordonnancement",
            "fabrication", "commande", "délai", "suivi"
        ],
        "mots_exclusifs": ["ordonnanceur", "planificateur production"],
        "synonymes": ["planificateur", "ordonnanceur"],
        "variations": ["programmateur de production", "gestionnaire des flux"]
    },
    
    "4323": {
        "titre": "Employés du service des transports",
        "description": "Employés qui organisent et suivent les transports et livraisons.",
        "mots_cles": [
            "employé transport", "agent d'exploitation",
            "transport", "expédition", "livraison", "planning",
            "tournée", "véhicule", "document transport", "suivi"
        ],
        "mots_exclusifs": ["employé transport", "agent d'exploitation"],
        "synonymes": ["agent d'exploitation", "gestionnaire transport"],
        "variations": ["régulateur de transport", "dispatcheur"]
    },
    
    "4411": {
        "titre": "Employés de bibliothèque",
        "description": "Employés qui assurent le service dans les bibliothèques.",
        "mots_cles": [
            "employé bibliothèque", "aide bibliothécaire",
            "bibliothèque", "livre", "classement", "prêt",
            "accueil", "rayonnage", "retour", "usager"
        ],
        "mots_exclusifs": ["employé bibliothèque", "aide bibliothécaire"],
        "synonymes": ["aide-bibliothécaire", "magasinier de bibliothèque"],
        "variations": ["agent de bibliothèque", "documentaliste adjoint"]
    },
    
    "4412": {
        "titre": "Employés de service du courrier",
        "description": "Employés qui trient et distribuent le courrier.",
        "mots_cles": [
            "facteur", "employé courrier", "préposé courrier",
            "courrier", "lettre", "colis", "distribution",
            "tri", "tournée", "poste"
        ],
        "mots_exclusifs": ["facteur", "employé courrier"],
        "synonymes": ["facteur", "préposé aux postes"],
        "variations": ["agent de tri", "distributeur"]
    },
    
    "4413": {
        "titre": "Codeurs, correcteurs d'épreuves et assimilés",
        "description": "Codeurs et correcteurs qui vérifient et codent des textes.",
        "mots_cles": [
            "codeur", "correcteur", "relecteur",
            "codage", "correction", "relecture", "texte",
            "épreuve", "erreur", "publication"
        ],
        "mots_exclusifs": ["codeur", "correcteur", "relecteur"],
        "synonymes": ["correcteur", "relecteur"],
        "variations": ["codeur de données", "lecteur-correcteur"]
    },
    
    "4414": {
        "titre": "Ecrivains publics et assimilés",
        "description": "Personnes qui aident le public à rédiger des écrits administratifs.",
        "mots_cles": [
            "écrivain public", "rédacteur public",
            "écriture", "rédaction", "courrier", "document",
            "aide", "public", "formulaire"
        ],
        "mots_exclusifs": ["écrivain public"],
        "synonymes": ["écrivain public", "rédacteur public"],
        "variations": ["rédacteur de CV", "conseiller en écriture"]
    },
    
    "4415": {
        "titre": "Classeurs-archivistes",
        "description": "Employés qui classent et archivent des documents.",
        "mots_cles": [
            "classeur", "archiviste", "documentaliste",
            "classement", "archive", "document", "dossier",
            "rangement", "cotation", "conservation"
        ],
        "mots_exclusifs": ["classeur", "archiviste"],
        "synonymes": ["archiviste", "classeur"],
        "variations": ["agent de classement", "gestionnaire de documents"]
    },
    
    "4416": {
        "titre": "Employés, service du personnel",
        "description": "Employés qui assistent le service des ressources humaines.",
        "mots_cles": [
            "employé RH", "assistant RH", "gestionnaire personnel",
            "ressources humaines", "dossier personnel", "administration",
            "recrutement", "formation", "absence"
        ],
        "mots_exclusifs": ["employé RH", "assistant RH"],
        "synonymes": ["assistant RH", "gestionnaire du personnel"],
        "variations": ["technicien RH", "collaborateur RH"]
    },
    
    "4419": {
        "titre": "Employés administratifs non classés ailleurs",
        "description": "Employés effectuant diverses tâches administratives non classées ailleurs.",
        "mots_cles": [
            "employé administratif divers", "agent administratif",
            "administration", "bureau", "tâches diverses"
        ],
        "mots_exclusifs": [],
        "synonymes": ["agent administratif", "employé de bureau"],
        "variations": ["commis administratif", "aide-administratif"]
    },
    
    # ============================================
    # CODES 5xxx - PERSONNEL DES SERVICES DIRECTS AUX PARTICULIERS, COMMERÇANTS ET VENDEURS
    # ============================================
    
    "5111": {
        "titre": "Agents d'accueil et stewards",
        "description": "Agents qui accueillent et informent le public dans divers lieux.",
        "mots_cles": [
            "agent accueil", "steward", "hôtesse accueil",
            "accueil", "client", "information", "orientation",
            "confort", "service", "aéroport", "gare", "événement"
        ],
        "mots_exclusifs": ["agent accueil", "steward", "hôtesse accueil"],
        "synonymes": ["hôte d'accueil", "agent d'accueil"],
        "variations": ["steward", "hôtesse de l'air", "agent d'escale"]
    },
    
    "5112": {
        "titre": "Contrôleurs et receveurs de transports publics",
        "description": "Agents qui contrôlent les titres de transport dans les transports publics.",
        "mots_cles": [
            "contrôleur transport", "receveur", "poinçonneur",
            "transport public", "ticket", "billet", "contrôle",
            "validation", "voyageur", "bus", "métro", "train"
        ],
        "mots_exclusifs": ["contrôleur transport", "receveur", "poinçonneur"],
        "synonymes": ["contrôleur", "receveur"],
        "variations": ["agent de contrôle", "inspecteur de transport"]
    },
    
    "5113": {
        "titre": "Guides",
        "description": "Guides qui accompagnent les visiteurs et commentent les sites touristiques.",
        "mots_cles": [
            "guide touristique", "guide conférencier", "guide accompagnateur",
            "guide", "touriste", "visite", "commentaire",
            "histoire", "culture", "monument", "musée"
        ],
        "mots_exclusifs": ["guide touristique", "guide conférencier"],
        "synonymes": ["guide touristique", "guide conférencier"],
        "variations": ["accompagnateur de voyage", "guide local"]
    },
    
    "5120": {
        "titre": "Cuisiniers",
        "description": "Cuisiniers qui préparent les plats dans les restaurants et collectivités.",
        "mots_cles": [
            "cuisinier", "commis cuisine", "chef de partie",
            "cuisine", "préparation", "cuisson", "plat",
            "restaurant", "recette", "ingrédient", "marmiton"
        ],
        "mots_exclusifs": ["cuisinier", "commis cuisine"],
        "synonymes": ["cuisinier", "chef de partie"],
        "variations": ["commis de cuisine", "second de cuisine"]
    },
    
    "5131": {
        "titre": "Serveurs",
        "description": "Serveurs qui prennent les commandes et servent les clients en salle.",
        "mots_cles": [
            "serveur", "serveuse", "employé salle",
            "restaurant", "café", "service", "client",
            "commande", "plat", "boisson", "débarrassage"
        ],
        "mots_exclusifs": ["serveur", "serveuse"],
        "synonymes": ["serveur", "garçon de café"],
        "variations": ["chef de rang", "commis de salle"]
    },
    
    "5132": {
        "titre": "Barmen",
        "description": "Barmen qui préparent et servent les boissons au bar.",
        "mots_cles": [
            "barman", "barmaid", "barman",
            "bar", "boisson", "cocktail", "préparation",
            "service", "client", "comptoir", "perfusion"
        ],
        "mots_exclusifs": ["barman", "barmaid"],
        "synonymes": ["barman", "barmaid"],
        "variations": ["chef barman", "mixologue"]
    },
    
    "5141": {
        "titre": "Coiffeurs",
        "description": "Coiffeurs qui coupent et coiffent les cheveux.",
        "mots_cles": [
            "coiffeur", "coiffeuse", "styliste capillaire",
            "coiffure", "cheveux", "coupe", "shampoing",
            "coloration", "mise en plis", "salon"
        ],
        "mots_exclusifs": ["coiffeur", "coiffeuse"],
        "synonymes": ["coiffeur", "styliste capillaire"],
        "variations": ["coloriste", "visagiste"]
    },
    
    "5142": {
        "titre": "Esthéticiens et assimilés",
        "description": "Esthéticiens qui prodiguent des soins de beauté.",
        "mots_cles": [
            "esthéticien", "esthéticienne", "cosmétologue",
            "soins beauté", "visage", "corps", "maquillage",
            "épilation", "manucure", "institut beauté"
        ],
        "mots_exclusifs": ["esthéticien", "esthéticienne"],
        "synonymes": ["esthéticien", "praticien de beauté"],
        "variations": ["maquilleur", "manucure", "spécialiste beauté"]
    },
    
    "5151": {
        "titre": "Intendants et superviseurs des services de nettoyage de bureaux, des hôtels et d'autres établissements",
        "description": "Responsables qui supervisent les équipes de nettoyage.",
        "mots_cles": [
            "intendant", "superviseur nettoyage", "responsable entretien",
            "nettoyage", "entretien", "équipe", "planning",
            "contrôle", "qualité", "produits", "matériel"
        ],
        "mots_exclusifs": ["intendant", "superviseur nettoyage"],
        "synonymes": ["responsable d'entretien", "chef d'équipe nettoyage"],
        "variations": ["gouvernante", "chef de brigade"]
    },
    
    "5152": {
        "titre": "Gouvernantes et intendants à domicile",
        "description": "Personnes qui gèrent l'organisation d'un domicile privé.",
        "mots_cles": [
            "gouvernante", "intendant", "maître maison",
            "maison", "domicile", "entretien", "organisation",
            "personnel", "réception", "service"
        ],
        "mots_exclusifs": ["gouvernante", "intendant"],
        "synonymes": ["gouvernante", "intendant"],
        "variations": ["maître d'hôtel particulier", "butler"]
    },
    
    "5153": {
        "titre": "Concierges",
        "description": "Concierges qui assurent la gestion et la surveillance d'un immeuble.",
        "mots_cles": [
            "concierge", "gardien immeuble", "syndic",
            "immeuble", "résidence", "accueil", "surveillance",
            "entretien", "travaux", "relation locataires"
        ],
        "mots_exclusifs": ["concierge", "gardien immeuble"],
        "synonymes": ["gardien", "concierge"],
        "variations": ["régisseur d'immeuble", "syndic"]
    },
    
    "5161": {
        "titre": "Astrologues, diseurs de bonne aventure et assimilés",
        "description": "Personnes qui pratiquent la divination et prédisent l'avenir.",
        "mots_cles": [
            "astrologue", "diseur bonne aventure", "voyant",
            "horoscope", "prédiction", "avenir", "tarot",
            "cartomancie", "spiritisme", "divination"
        ],
        "mots_exclusifs": ["astrologue", "voyant", "cartomancien"],
        "synonymes": ["voyant", "médium", "astrologue"],
        "variations": ["cartomancien", "numérologue", "spirite"]
    },
    
    "5162": {
        "titre": "Personnel de compagnie et valets de chambre",
        "description": "Personnes qui accompagnent et assistent des personnes.",
        "mots_cles": [
            "personnel compagnie", "valet chambre", "femme chambre",
            "compagnie", "service personnel", "aide",
            "personne âgée", "hôtel", "maison"
        ],
        "mots_exclusifs": ["personnel compagnie", "valet chambre"],
        "synonymes": ["valet", "femme de chambre"],
        "variations": ["aide à domicile", "gardien de nuit"]
    },
    
    "5163": {
        "titre": "Agents de pompes funèbres et embaumeurs",
        "description": "Agents qui organisent les funérailles et préparent les défunts.",
        "mots_cles": [
            "agent funéraire", "embaumeur", "thanatopracteur",
            "pompes funèbres", "funérailles", "décès",
            "préparation corps", "cérémonie", "deuil"
        ],
        "mots_exclusifs": ["agent funéraire", "embaumeur", "thanatopracteur"],
        "synonymes": ["conseiller funéraire", "thanatopracteur"],
        "variations": ["porteur", "maître de cérémonie"]
    },
    
    "5164": {
        "titre": "Toiletteurs et gardiens d'animaux",
        "description": "Personnes qui toilettent et gardent les animaux domestiques.",
        "mots_cles": [
            "toiletteur", "gardien animaux", "pet sitter",
            "animal", "toilettage", "soins", "garde",
            "chien", "chat", "salon toilettage"
        ],
        "mots_exclusifs": ["toiletteur", "pet sitter"],
        "synonymes": ["toiletteur canin", "pet sitter"],
        "variations": ["éducateur canin", "comportementaliste animalier"]
    },
    
    "5165": {
        "titre": "Moniteurs d'auto-école",
        "description": "Moniteurs qui enseignent la conduite automobile.",
        "mots_cles": [
            "moniteur auto-école", "enseignant conduite", "instructeur",
            "auto-école", "conduite", "code", "leçon",
            "permis", "élève", "véhicule", "apprentissage"
        ],
        "mots_exclusifs": ["moniteur auto-école", "enseignant conduite"],
        "synonymes": ["moniteur de conduite", "instructeur auto-école"],
        "variations": ["enseignant de la route", "formateur permis"]
    },
    
    "5169": {
        "titre": "Personnel des services directs aux particuliers, non classé ailleurs",
        "description": "Personnel offrant divers services aux particuliers.",
        "mots_cles": [
            "employé services particuliers", "prestataire services",
            "services", "particulier", "aide", "divers"
        ],
        "mots_exclusifs": [],
        "synonymes": ["prestataire de services", "aide à domicile"],
        "variations": ["employé de maison", "aide ménagère"]
    },
    
    "5211": {
        "titre": "Vendeurs à l'étal et sur les marchés",
        "description": "Vendeurs qui vendent sur les marchés et étals.",
        "mots_cles": [
            "vendeur marché", "forain", "commerçant ambulant",
            "marché", "étal", "vente", "client",
            "produits", "alimentation", "textile", "bazar"
        ],
        "mots_exclusifs": ["vendeur marché", "forain"],
        "synonymes": ["forain", "commerçant ambulant"],
        "variations": ["marchand", "étalagiste"]
    },
    
    "5212": {
        "titre": "Vendeurs ambulants de comestibles",
        "description": "Vendeurs qui vendent des aliments dans la rue.",
        "mots_cles": [
            "vendeur ambulant", "marchand ambulant", "vendeur rue",
            "ambulant", "rue", "comestible", "aliment",
            "nourriture", "snack", "glace", "cacahuète"
        ],
        "mots_exclusifs": ["vendeur ambulant", "marchand ambulant"],
        "synonymes": ["vendeur de rue", "marchand ambulant"],
        "variations": ["vendeur de glaces", "marchand de beignets"]
    },
    
    "5221": {
        "titre": "Commerçants, magasins",
        "description": "Commerçants propriétaires de leur magasin.",
        "mots_cles": [
            "commerçant", "patron magasin", "petit commerce",
            "magasin", "commerce", "boutique", "gestion",
            "vente", "clients", "stock", "approvisionnement"
        ],
        "mots_exclusifs": ["commerçant", "patron magasin"],
        "synonymes": ["commerçant", "détaillant"],
        "variations": ["boutiquier", "détaillant"]
    },
    
    "5222": {
        "titre": "Superviseurs, magasins",
        "description": "Responsables qui supervisent le travail dans les magasins.",
        "mots_cles": [
            "superviseur magasin", "responsable rayon", "chef secteur",
            "magasin", "rayon", "équipe", "supervision",
            "vente", "merchandising", "clients"
        ],
        "mots_exclusifs": ["superviseur magasin", "responsable rayon"],
        "synonymes": ["chef de rayon", "responsable de magasin"],
        "variations": ["manager de rayon", "team leader commerce"]
    },
    
    "5223": {
        "titre": "Vendeurs, magasin",
        "description": "Vendeurs qui conseillent les clients et vendent en magasin.",
        "mots_cles": [
            "vendeur", "vendeuse", "conseiller vente",
            "magasin", "vente", "client", "conseil",
            "rayon", "caisse", "étiquetage", "facing"
        ],
        "mots_exclusifs": ["vendeur", "conseiller vente"],
        "synonymes": ["conseiller de vente", "vendeur"],
        "variations": ["employé de commerce", "assistant de vente"]
    },
    
    "5230": {
        "titre": "Caissiers et billettistes",
        "description": "Caissiers qui enregistrent les achats et encaissent les paiements.",
        "mots_cles": [
            "caissier", "caissière", "billettiste",
            "caisse", "encaissement", "client", "paiement",
            "espèces", "carte", "ticket", "monnaie"
        ],
        "mots_exclusifs": ["caissier", "billettiste"],
        "synonymes": ["caissier", "hôte de caisse"],
        "variations": ["guichetier", "préposé à la caisse"]
    },
    
    "5241": {
        "titre": "Mannequins et autres modèles",
        "description": "Mannequins qui présentent des vêtements ou posent pour des artistes.",
        "mots_cles": [
            "mannequin", "modèle", "mannequinat",
            "défilé", "photographie", "pose", "création",
            "mode", "présentation", "vêtement"
        ],
        "mots_exclusifs": ["mannequin", "modèle"],
        "synonymes": ["mannequin", "modèle"],
        "variations": ["top model", "mannequin cabine"]
    },
    
    "5242": {
        "titre": "Démonstrateurs en magasin",
        "description": "Démonstrateurs qui font essayer les produits en magasin.",
        "mots_cles": [
            "démonstrateur", "animateur vente", "promoteur",
            "démonstration", "produit", "magasin", "client",
            "dégustation", "essai", "animation", "vente"
        ],
        "mots_exclusifs": ["démonstrateur", "animateur vente"],
        "synonymes": ["animateur de vente", "promoteur des ventes"],
        "variations": ["hôte de caisse", "merchandiser"]
    },
    
    "5243": {
        "titre": "Vendeurs au porte à porte",
        "description": "Vendeurs qui se déplacent au domicile des clients pour vendre.",
        "mots_cles": [
            "vendeur porte porte", "démarchage domicile",
            "porte à porte", "domicile", "prospection",
            "démonstration", "commande", "client", "rendez-vous"
        ],
        "mots_exclusifs": ["vendeur porte porte", "démarchage domicile"],
        "synonymes": ["vendeur à domicile", "VDI"],
        "variations": ["prospecteur", "représentant à domicile"]
    },
    
    "5244": {
        "titre": "Télévendeurs",
        "description": "Vendeurs qui vendent par téléphone.",
        "mots_cles": [
            "télévendeur", "téléprospecteur", "commercial téléphone",
            "téléphone", "vente", "prospection", "appel",
            "client", "commande", "argumentaire"
        ],
        "mots_exclusifs": ["télévendeur", "téléprospecteur"],
        "synonymes": ["téléprospecteur", "téléconseiller commercial"],
        "variations": ["commercial téléphonique", "chargé de prospection"]
    },
    
    "5245": {
        "titre": "Pompistes",
        "description": "Employés qui servent le carburant dans les stations-service.",
        "mots_cles": [
            "pompiste", "employé station service",
            "station service", "essence", "carburant",
            "client", "paiement", "dépannage"
        ],
        "mots_exclusifs": ["pompiste"],
        "synonymes": ["pompiste", "employé de station"],
        "variations": ["stationnaire", "agent de pompe"]
    },
    
    "5246": {
        "titre": "Commis au comptoir, restauration rapide",
        "description": "Employés qui servent au comptoir dans la restauration rapide.",
        "mots_cles": [
            "commis comptoir", "équipier fast food", "employé restauration rapide",
            "comptoir", "restauration rapide", "fast food",
            "commande", "service", "client", "cuisine simple", "caisse"
        ],
        "mots_exclusifs": ["commis comptoir", "équipier fast food"],
        "synonymes": ["équipier", "employé de restauration rapide"],
        "variations": ["hôte de caisse", "préparateur de commandes"]
    },
    
    "5249": {
        "titre": "Vendeurs non classés ailleurs",
        "description": "Vendeurs dans divers contextes non classés ailleurs.",
        "mots_cles": [
            "vendeur divers", "commercial divers",
            "vente", "client", "prospection", "négociation"
        ],
        "mots_exclusifs": [],
        "synonymes": ["vendeur", "commercial"],
        "variations": ["conseiller de vente", "chargé de clientèle"]
    },
    
    # ============================================
    # CODES 5xxx - PERSONNEL DES SERVICES (suite)
    # ============================================
    
    "5311": {
        "titre": "Gardes d'enfants",
        "description": "Personnes qui gardent les enfants à domicile ou en crèche familiale.",
        "mots_cles": [
            "nounou", "assistante maternelle", "garde enfant",
            "enfant", "garde", "soins", "activités",
            "repas", "coucher", "jeux", "famille"
        ],
        "mots_exclusifs": ["nounou", "assistante maternelle"],
        "synonymes": ["nounou", "assistante maternelle", "garde d'enfants"],
        "variations": ["baby-sitter", "gardienne", "nourrice"]
    },
    
    "5312": {
        "titre": "Aides-enseignants",
        "description": "Aides qui assistent les enseignants dans les classes.",
        "mots_cles": [
            "aide enseignant", "auxiliaire éducatif", "assistant scolaire",
            "école", "classe", "élève", "aide", "soutien",
            "activités", "surveillance", "enseignant"
        ],
        "mots_exclusifs": ["aide enseignant", "auxiliaire éducatif"],
        "synonymes": ["assistant d'éducation", "auxiliaire de vie scolaire"],
        "variations": ["AVS", "AESH"]
    },
    
    "5321": {
        "titre": "Aides-soignants en institution",
        "description": "Aides-soignants qui assistent les personnes dépendantes en institution.",
        "mots_cles": [
            "aide-soignant", "auxiliaire de vie", "soignant",
            "soins", "patient", "hôpital", "EHPAD",
            "toilette", "repas", "confort", "accompagnement"
        ],
        "mots_exclusifs": ["aide-soignant"],
        "synonymes": ["aide-soignant", "auxiliaire de soins"],
        "variations": ["aide médico-psychologique", "AMP"]
    },
    
    "5322": {
        "titre": "Aides-soignants à domicile",
        "description": "Aides qui assistent les personnes dépendantes à leur domicile.",
        "mots_cles": [
            "auxiliaire vie sociale", "aide à domicile", "employé domicile",
            "domicile", "personne âgée", "handicapé", "aide",
            "toilette", "ménage", "courses", "compagnie"
        ],
        "mots_exclusifs": ["auxiliaire vie sociale"],
        "synonymes": ["auxiliaire de vie sociale", "aide à domicile"],
        "variations": ["AVS", "gardien de nuit"]
    },
    
    "5329": {
        "titre": "Personnel soignant et assimilé, non classé ailleurs",
        "description": "Personnel soignant dans divers contextes non classés ailleurs.",
        "mots_cles": [
            "personnel soignant divers", "auxiliaire médical",
            "soins", "aide", "patient", "accompagnement"
        ],
        "mots_exclusifs": [],
        "synonymes": ["soignant", "aide-soignant polyvalent"],
        "variations": ["auxiliaire de santé", "préposé aux bénéficiaires"]
    },
    
    "5411": {
        "titre": "Pompiers",
        "description": "Pompiers qui luttent contre les incendies et portent secours.",
        "mots_cles": [
            "pompier", "sapeur-pompier", "soldat feu",
            "incendie", "feu", "secours", "urgence",
            "accident", "intervention", "caserne", "protection"
        ],
        "mots_exclusifs": ["pompier", "sapeur-pompier"],
        "synonymes": ["sapeur-pompier", "pompier"],
        "variations": ["pompier volontaire", "pompier professionnel"]
    },
    
    "5412": {
        "titre": "Agents de police",
        "description": "Policiers qui assurent la sécurité et le respect de la loi.",
        "mots_cles": [
            "policier", "agent police", "gardien paix",
            "police", "sécurité", "patrouille", "intervention",
            "loi", "ordre", "protection", "enquête"
        ],
        "mots_exclusifs": ["policier", "agent police"],
        "synonymes": ["policier", "gardien de la paix"],
        "variations": ["officier de police", "lieutenant de police"]
    },
    
    "5413": {
        "titre": "Gardiens de prison",
        "description": "Surveillants qui assurent la sécurité dans les prisons.",
        "mots_cles": [
            "gardien prison", "surveillant pénitentiaire",
            "prison", "détenu", "surveillance", "sécurité",
            "établissement pénitentiaire", "incarcération"
        ],
        "mots_exclusifs": ["gardien prison", "surveillant pénitentiaire"],
        "synonymes": ["surveillant de prison", "gardien de prison"],
        "variations": ["agent pénitentiaire", "maton"]
    },
    
    "5414": {
        "titre": "Agents de sécurité",
        "description": "Agents qui assurent la sécurité des biens et des personnes.",
        "mots_cles": [
            "agent sécurité", "vigile", "gardien sécurité",
            "sécurité", "surveillance", "contrôle accès",
            "ronde", "vidéosurveillance", "protection"
        ],
        "mots_exclusifs": ["agent sécurité", "vigile"],
        "synonymes": ["agent de sécurité", "vigile"],
        "variations": ["gardien", "maître-chien"]
    },
    
    "5419": {
        "titre": "Personnel des services de protection et de sécurité, non classé ailleurs",
        "description": "Personnel de sécurité dans divers contextes non classés ailleurs.",
        "mots_cles": [
            "agent sécurité divers", "personnel protection",
            "sécurité", "protection", "surveillance"
        ],
        "mots_exclusifs": [],
        "synonymes": ["agent de protection", "personnel de sécurité"],
        "variations": ["agent de sûreté", "gardien de nuit"]
    },
    
    # ============================================
    # CODES 6xxx - AGRICULTEURS ET OUVRIERS QUALIFIÉS
    # ============================================
    
    "6111": {
        "titre": "Agriculteurs et ouvriers qualifiés, cultures de plein champ",
        "description": "Agriculteurs qui cultivent des céréales et cultures en plein champ.",
        "mots_cles": [
            "agriculteur", "cultivateur", "céréalier",
            "champ", "culture", "plein champ", "tracteur",
            "moisson", "récolte", "labour", "semis"
        ],
        "mots_exclusifs": ["céréalier", "cultivateur"],
        "synonymes": ["agriculteur", "céréalier"],
        "variations": ["grandes cultures", "polyculteur"]
    },
    
    "6112": {
        "titre": "Arboriculteurs et ouvriers qualifiés de l'arboriculture",
        "description": "Agriculteurs spécialisés dans la culture des arbres fruitiers.",
        "mots_cles": [
            "arboriculteur", "pépiniériste", "fruitier",
            "arbre", "verger", "fruit", "plantation",
            "taille", "récolte", "pépinière"
        ],
        "mots_exclusifs": ["arboriculteur", "pépiniériste"],
        "synonymes": ["arboriculteur", "producteur de fruits"],
        "variations": ["verger", "pomiculteur"]
    },
    
    "6113": {
        "titre": "Agriculteurs et ouvriers qualifiés de l'horticulture et des pépinières",
        "description": "Agriculteurs qui cultivent des fleurs, plantes et légumes en horticulture.",
        "mots_cles": [
            "horticulteur", "pépiniériste", "maraîcher",
            "horticulture", "pépinière", "fleur", "plante",
            "serre", "culture", "vente"
        ],
        "mots_exclusifs": ["horticulteur", "maraîcher"],
        "synonymes": ["horticulteur", "maraîcher"],
        "variations": ["producteur de légumes", "fleuriste"]
    },
    
    "6114": {
        "titre": "Agriculteurs et ouvriers qualifiés, cultures diversifiées",
        "description": "Agriculteurs qui pratiquent plusieurs types de cultures.",
        "mots_cles": [
            "agriculteur diversifié", "polyculteur",
            "cultures diverses", "variées", "assolement",
            "rotation", "productions multiples"
        ],
        "mots_exclusifs": ["polyculteur"],
        "synonymes": ["polyculteur", "agriculteur diversifié"],
        "variations": ["agriculture mixte"]
    },
    
    "6121": {
        "titre": "Eleveurs et ouvriers qualifiés de l'élevage de bétail",
        "description": "Éleveurs qui s'occupent de l'élevage de bovins pour la viande ou le lait.",
        "mots_cles": [
            "éleveur", "bouvier", "vacquier", "berger",
            "bétail", "vache", "veau", "taureau", "troupeau",
            "pâturage", "stabulation", "traite", "alimentation",
            "soins vétérinaires", "reproduction", "veaux"
        ],
        "mots_exclusifs": ["éleveur", "bouvier", "vacquier"],
        "synonymes": ["éleveur bovin", "producteur laitier"],
        "variations": ["naisseur", "engraisseur"]
    },
    
    "6122": {
        "titre": "Aviculteurs et ouvriers qualifiés de l'aviculture",
        "description": "Éleveurs qui produisent des volailles et des œufs.",
        "mots_cles": [
            "aviculteur", "éleveur volailles", "producteur œufs",
            "poulet", "poule", "coq", "dinde", "canard",
            "oie", "volaille", "œuf", "cage", "poulailler",
            "alimentation", "ramassage œufs", "abattage"
        ],
        "mots_exclusifs": ["aviculteur", "éleveur volailles"],
        "synonymes": ["aviculteur", "producteur de volailles"],
        "variations": ["élevage de poules", "pondeur"]
    },
    
    "6123": {
        "titre": "Apiculteurs, sériciculteurs et ouvriers qualifiés de l'apiculture et de la sériciculture",
        "description": "Apiculteurs qui élèvent des abeilles pour le miel, et sériciculteurs qui élèvent des vers à soie.",
        "mots_cles": [
            "apiculteur", "producteur miel", "ruche",
            "abeille", "miel", "cire", "pollen", "gelée royale",
            "rucher", "essaim", "récolte", "extraction",
            "sériciculteur", "ver soie", "cocon"
        ],
        "mots_exclusifs": ["apiculteur", "sériciculteur"],
        "synonymes": ["apiculteur", "producteur de miel"],
        "variations": ["éleveur d'abeilles", "miellerie"]
    },
    
    "6129": {
        "titre": "Eleveurs et ouvriers qualifiés de l'élevage commercial et assimilés, non classés ailleurs",
        "description": "Éleveurs spécialisés dans d'autres types d'élevage non classés ailleurs.",
        "mots_cles": [
            "éleveur divers", "élevage spécialisé", "animal",
            "élevage", "soins", "alimentation", "reproduction"
        ],
        "mots_exclusifs": [],
        "synonymes": ["éleveur", "producteur animal"],
        "variations": ["élevage ovin", "élevage caprin", "élevage équin"]
    },
    
    "6130": {
        "titre": "Agriculteurs et ouvriers qualifiés des cultures et de l'élevage à but commercial",
        "description": "Agriculteurs qui pratiquent à la fois des cultures et de l'élevage dans une exploitation commerciale.",
        "mots_cles": [
            "agriculteur", "polyculteur", "éleveur",
            "ferme", "mixte", "culture", "élevage",
            "exploitation", "production", "commerciale"
        ],
        "mots_exclusifs": ["polyculteur-éleveur"],
        "synonymes": ["agriculteur", "éleveur-cultivateur"],
        "variations": ["exploitation mixte", "polyculture-élevage"]
    },
    
    "6210": {
        "titre": "Exploitants et ouvriers forestiers",
        "description": "Travailleurs qui exploitent et entretiennent les forêts.",
        "mots_cles": [
            "forestier", "bûcheron", "ouvrier forestier",
            "forêt", "bois", "arbre", "abattage", "élagage",
            "débardage", "sylviculture", "reboisement", "tronçonneuse"
        ],
        "mots_exclusifs": ["forestier", "bûcheron"],
        "synonymes": ["bûcheron", "sylviculteur"],
        "variations": ["élagueur", "débardeur", "exploitant forestier"]
    },
    
    "6221": {
        "titre": "Aquaculteurs et ouvriers de l'aquaculture",
        "description": "Aquaculteurs qui élèvent des poissons et coquillages en milieu aquatique.",
        "mots_cles": [
            "aquaculteur", "pisciculteur", "conchyliculteur",
            "poisson", "coquillage", "huître", "moule",
            "crevette", "élevage", "bassin", "étang", "mer"
        ],
        "mots_exclusifs": ["aquaculteur", "pisciculteur", "conchyliculteur"],
        "synonymes": ["aquaculteur", "pisciculteur"],
        "variations": ["ostréiculteur", "mytiliculteur"]
    },
    
    "6222": {
        "titre": "Pêcheurs de la pêche côtière et en eaux intérieures",
        "description": "Pêcheurs qui pratiquent la pêche près des côtes ou dans les eaux intérieures.",
        "mots_cles": [
            "pêcheur côtier", "pêcheur lac", "marin pêcheur",
            "pêche", "côtière", "fleuve", "lac", "bateau",
            "filet", "ligne", "casier", "poisson", "crustacé"
        ],
        "mots_exclusifs": ["pêcheur côtier", "marin pêcheur"],
        "synonymes": ["pêcheur", "marin-pêcheur"],
        "variations": ["pêche artisanale", "petite pêche"]
    },
    
    "6223": {
        "titre": "Pêcheurs de la pêche en haute mer",
        "description": "Pêcheurs qui pratiquent la pêche au large, en haute mer.",
        "mots_cles": [
            "pêcheur hauturier", "marin pêcheur", "pêche lointaine",
            "haute mer", "océan", "chalutier", "palangrier",
            "grande pêche", "campagne", "poisson", "congélateur"
        ],
        "mots_exclusifs": ["pêcheur hauturier"],
        "synonymes": ["pêcheur hauturier", "marin de grande pêche"],
        "variations": ["grande pêche", "pêche industrielle"]
    },
    
    "6224": {
        "titre": "Chasseurs et trappeurs",
        "description": "Chasseurs qui chassent le gibier, et trappeurs qui capturent des animaux pour leur fourrure.",
        "mots_cles": [
            "chasseur", "trappeur", "piégeur",
            "chasse", "gibier", "animal sauvage", "fusil",
            "piège", "fourrure", "permis", "garde"
        ],
        "mots_exclusifs": ["chasseur", "trappeur", "piégeur"],
        "synonymes": ["chasseur", "trappeur"],
        "variations": ["piégeur", "gard-chasse"]
    },
    
    "6310": {
        "titre": "Agriculteurs, subsistance",
        "description": "Agriculteurs qui cultivent pour leur propre subsistance et celle de leur famille.",
        "mots_cles": [
            "agriculteur subsistance", "paysan", "petit exploitant",
            "subsistance", "autoconsommation", "famille",
            "petite exploitation", "vivres", "survie"
        ],
        "mots_exclusifs": ["agriculteur subsistance", "autoconsommation"],
        "synonymes": ["agriculteur de subsistance", "paysan"],
        "variations": ["vivrier", "petite agriculture"]
    },
    
    "6320": {
        "titre": "Eleveurs de bétail, subsistance",
        "description": "Éleveurs qui élèvent du bétail pour leur propre subsistance et celle de leur famille.",
        "mots_cles": [
            "éleveur subsistance", "pasteur", "gardien troupeau",
            "subsistance", "autoconsommation", "famille",
            "troupeau", "lait", "viande", "survie"
        ],
        "mots_exclusifs": ["éleveur subsistance"],
        "synonymes": ["pasteur", "éleveur traditionnel"],
        "variations": ["élevage familial", "pasteur nomade"]
    },
    
    "6330": {
        "titre": "Agriculteurs et éleveurs, subsistance",
        "description": "Agriculteurs qui pratiquent à la fois cultures et élevage pour leur subsistance.",
        "mots_cles": [
            "agriculteur subsistance", "polyculteur subsistance",
            "subsistance", "autoconsommation", "mixte",
            "petite exploitation", "famille", "vivres"
        ],
        "mots_exclusifs": [],
        "synonymes": ["agriculteur de subsistance"],
        "variations": ["polyculture-élevage de subsistance"]
    },
    
    "6340": {
        "titre": "Pêcheurs, chasseurs, trappeurs et cueilleurs, subsistance",
        "description": "Personnes qui vivent de la pêche, chasse ou cueillette pour leur subsistance.",
        "mots_cles": [
            "pêcheur subsistance", "chasseur subsistance", "cueilleur",
            "subsistance", "autoconsommation", "famille",
            "pêche", "chasse", "cueillette", "survie"
        ],
        "mots_exclusifs": ["cueilleur"],
        "synonymes": ["pêcheur traditionnel", "chasseur-cueilleur"],
        "variations": ["autochtone", "peuple premier"]
    },
    
    # ============================================
    # CODES 7xxx - MÉTIERS DE L'ARTISANAT
    # ============================================
    
    "7111": {
        "titre": "Constructeurs de maisons",
        "description": "Artisans qui construisent des maisons, principalement en bois.",
        "mots_cles": [
            "constructeur maison", "charpentier", "menuisier",
            "maison", "construction", "ossature", "charpente",
            "bois", "mur", "toit", "chantier", "bâtiment"
        ],
        "mots_exclusifs": ["constructeur maison"],
        "synonymes": ["constructeur de maisons", "maître d'œuvre"],
        "variations": ["constructeur bois", "maison ossature bois"]
    },
    
    "7112": {
        "titre": "Maçons",
        "description": "Maçons qui construisent des murs et des structures en brique, parpaing ou pierre.",
        "mots_cles": [
            "maçon", "briquetier", "maçonnerie",
            "brique", "parpaing", "pierre", "mortier",
            "ciment", "fondation", "mur", "cloison", "chape"
        ],
        "mots_exclusifs": ["maçon", "briquetier"],
        "synonymes": ["maçon", "ouvrier maçon"],
        "variations": ["maçon VRD", "maçon bâtiment"]
    },
    
    "7113": {
        "titre": "Fendeurs et tailleurs de pierre",
        "description": "Artisans qui taillent et fendent la pierre pour la construction ou la décoration.",
        "mots_cles": [
            "tailleur pierre", "fendeur pierre", "sculpteur pierre",
            "pierre", "taille", "fendage", "sculpture",
            "bloc", "carrière", "monument", "construction"
        ],
        "mots_exclusifs": ["tailleur pierre", "fendeur pierre"],
        "synonymes": ["tailleur de pierre", "sculpteur sur pierre"],
        "variations": ["lapidaire", "marbrier"]
    },
    
    "7114": {
        "titre": "Constructeurs en béton armé, maçons ragréeurs et assimilés",
        "description": "Ouvriers qui réalisent des structures en béton armé et effectuent les finitions.",
        "mots_cles": [
            "constructeur béton", "coffreur", "ferrailleur",
            "béton armé", "coffrage", "ferraillage", "coulage",
            "ragréage", "finition", "lissage", "enduit"
        ],
        "mots_exclusifs": ["coffreur", "ferrailleur"],
        "synonymes": ["coffreur", "ferrailleur", "bétonneur"],
        "variations": ["maçon béton", "ragréeur"]
    },
    
    "7115": {
        "titre": "Charpentiers en bois et menuisiers du bâtiment",
        "description": "Charpentiers et menuisiers qui travaillent le bois pour la construction.",
        "mots_cles": [
            "charpentier bois", "menuisier bâtiment", "charpente",
            "bois", "charpente", "toit", "ferme", "ossature",
            "menuiserie", "fenêtre", "porte", "escalier"
        ],
        "mots_exclusifs": ["charpentier bois", "menuisier bâtiment"],
        "synonymes": ["charpentier", "menuisier"],
        "variations": ["charpentier traditionnel", "menuisier de chantier"]
    },
    
    "7119": {
        "titre": "Métiers qualifiés du bâtiment (gros oeuvre) et assimilés non classés ailleurs",
        "description": "Ouvriers qualifiés du bâtiment spécialisés dans le gros oeuvre.",
        "mots_cles": [
            "ouvrier bâtiment", "métier gros oeuvre", "construction",
            "bâtiment", "chantier", "gros oeuvre", "structure"
        ],
        "mots_exclusifs": [],
        "synonymes": ["ouvrier du bâtiment", "ouvrier gros oeuvre"],
        "variations": ["maçon", "coffreur", "ferrailleur"]
    },
    
    "7121": {
        "titre": "Couvreurs et zingueurs",
        "description": "Artisans qui installent et réparent les toitures et les éléments en zinc.",
        "mots_cles": [
            "couvreur", "zingueur", "toiture",
            "toit", "tuile", "ardoise", "zinc", "étanchéité",
            "gouttière", "cheneau", "faîtage", "isolation"
        ],
        "mots_exclusifs": ["couvreur", "zingueur"],
        "synonymes": ["couvreur", "zingueur"],
        "variations": ["couvreur-zingueur", "ardoisier"]
    },
    
    "7122": {
        "titre": "Poseurs de revêtements de sol et carreleurs",
        "description": "Artisans qui posent des carrelages et autres revêtements de sol.",
        "mots_cles": [
            "carreleur", "poseur sol", "chapiste",
            "carrelage", "sol", "faïence", "mosaïque",
            "chape", "joint", "pose", "coupe", "niveau"
        ],
        "mots_exclusifs": ["carreleur", "chapiste"],
        "synonymes": ["carreleur", "poseur de sols"],
        "variations": ["solier", "mosaïste"]
    },
    
    "7123": {
        "titre": "Plâtriers",
        "description": "Artisans qui réalisent des ouvrages en plâtre et des enduits.",
        "mots_cles": [
            "plâtrier", "staffeur", "staff",
            "plâtre", "cloison", "plafond", "enduit",
            "lissage", "staff", "ornement", "moulure"
        ],
        "mots_exclusifs": ["plâtrier", "staffeur"],
        "synonymes": ["plâtrier", "staffeur"],
        "variations": ["plaquiste", "staffeur-ornemaniste"]
    },
    
    "7124": {
        "titre": "Monteurs en isolation thermique et acoustique",
        "description": "Ouvriers qui installent l'isolation thermique et acoustique dans les bâtiments.",
        "mots_cles": [
            "isolateur", "monteur isolation", "calorifugeur",
            "isolation", "thermique", "acoustique", "laine verre",
            "polystyrène", "calorifugeage", "étanchéité"
        ],
        "mots_exclusifs": ["isolateur", "calorifugeur"],
        "synonymes": ["isolateur", "calorifugeur"],
        "variations": ["poseur d'isolation", "ITE"]
    },
    
    "7125": {
        "titre": "Vitriers",
        "description": "Artisans qui installent et remplacent les vitres et miroirs.",
        "mots_cles": [
            "vitrier", "miraliste", "poseur vitre",
            "vitre", "verre", "miroir", "double vitrage",
            "coupe", "pose", "fenêtre", "bris", "remplacement"
        ],
        "mots_exclusifs": ["vitrier", "miraliste"],
        "synonymes": ["vitrier", "miroitier"],
        "variations": ["poseur de vitres", "miraliste"]
    },
    
    "7126": {
        "titre": "Plombiers et tuyauteurs",
        "description": "Plombiers qui installent et dépannent les installations sanitaires et de chauffage.",
        "mots_cles": [
            "plombier", "tuyauteur", "installateur sanitaire",
            "plomberie", "tuyau", "canalisation", "robinet",
            "chauffe-eau", "sanitaire", "fuite", "débouchage",
            "installation", "dépannage"
        ],
        "mots_exclusifs": ["plombier", "tuyauteur"],
        "synonymes": ["plombier", "tuyauteur"],
        "variations": ["installateur sanitaire", "plombier chauffagiste"]
    },
    
    "7127": {
        "titre": "Mécaniciens-installateurs réfrigération et climatisation",
        "description": "Techniciens qui installent et maintiennent les systèmes de réfrigération et climatisation.",
        "mots_cles": [
            "frigoriste", "climaticien", "installateur clim",
            "réfrigération", "climatisation", "froid", "pompe chaleur",
            "circuit frigorifique", "fluide", "dépannage", "maintenance"
        ],
        "mots_exclusifs": ["frigoriste", "climaticien"],
        "synonymes": ["frigoriste", "climaticien"],
        "variations": ["technicien froid", "installateur climatisation"]
    },
    
    "7131": {
        "titre": "Peintres en bâtiment et poseurs de papiers peints",
        "description": "Peintres qui appliquent peintures et revêtements muraux dans les bâtiments.",
        "mots_cles": [
            "peintre bâtiment", "peintre", "tapissier",
            "peinture", "badigeon", "lasure", "papier peint",
            "revêtement mural", "préparation surface", "ponçage"
        ],
        "mots_exclusifs": ["peintre bâtiment", "tapissier"],
        "synonymes": ["peintre en bâtiment", "peintre décorateur"],
        "variations": ["peintre", "tapissier"]
    },
    
    "7132": {
        "titre": "Laqueurs, vernisseurs et assimilés",
        "description": "Ouvriers qui appliquent des laques et vernis sur diverses surfaces.",
        "mots_cles": [
            "laqueur", "vernisseur", "peintre industriel",
            "laque", "vernis", "peinture industrielle",
            "pistolet", "cabine peinture", "finition", "brillant"
        ],
        "mots_exclusifs": ["laqueur", "vernisseur"],
        "synonymes": ["laqueur", "vernisseur"],
        "variations": ["peintre industriel", "applicateur"]
    },
    
    "7133": {
        "titre": "Ravaleurs de façades et ramoneurs",
        "description": "Ouvriers qui rénovent les façades et ramonent les cheminées.",
        "mots_cles": [
            "ravaleur façade", "ravalement", "façade",
            "nettoyage façade", "rénovation", "enduit extérieur",
            "ramoneur", "cheminée", "ramonage", "conduit"
        ],
        "mots_exclusifs": ["ravaleur façade", "ramoneur"],
        "synonymes": ["ravaleur", "ramoneur"],
        "variations": ["nettoyeur de façades", "ramoneur de cheminées"]
    },
    
    "7211": {
        "titre": "Mouleurs et noyauteurs de fonderie",
        "description": "Ouvriers qui fabriquent des moules pour la fonderie.",
        "mots_cles": [
            "mouleur", "noyauteur", "fondeur",
            "moule", "noyau", "fonderie", "métal fondu",
            "sable", "moulage", "coulée", "pièce métallique"
        ],
        "mots_exclusifs": ["mouleur", "noyauteur"],
        "synonymes": ["mouleur", "noyauteur"],
        "variations": ["fondeur", "mouleur sable"]
    },
    
    "7212": {
        "titre": "Soudeurs et oxycoupeurs",
        "description": "Soudeurs qui assemblent des pièces métalliques par soudage.",
        "mots_cles": [
            "soudeur", "oxycoupeur", "chalumiste",
            "soudure", "oxycoupage", "arc électrique", "chalumeau",
            "métal", "acier", "inox", "assemblage", "cordon"
        ],
        "mots_exclusifs": ["soudeur", "oxycoupeur"],
        "synonymes": ["soudeur", "chalumiste"],
        "variations": ["soudeur à l'arc", "soudeur TIG", "soudeur MIG"]
    },
    
    "7213": {
        "titre": "Tôliers-chaudronniers",
        "description": "Artisans qui travaillent la tôle et fabriquent des pièces en chaudronnerie.",
        "mots_cles": [
            "tôlier", "chaudronnier", "ferblantier",
            "tôle", "chaudronnerie", "formage", "cintrage",
            "découpe", "assemblage", "cuivre", "inox", "acier"
        ],
        "mots_exclusifs": ["tôlier", "chaudronnier"],
        "synonymes": ["chaudronnier", "tôlier"],
        "variations": ["ferblantier", "chaudronnier industriel"]
    },
    
    "7214": {
        "titre": "Charpentiers métalliers et monteurs de charpentes métalliques",
        "description": "Ouvriers qui fabriquent et montent des charpentes en métal.",
        "mots_cles": [
            "charpentier métallier", "monteur charpente",
            "charpente métallique", "acier", "poutrelle",
            "montage", "assemblage", "boulonnage", "soudure"
        ],
        "mots_exclusifs": ["charpentier métallier"],
        "synonymes": ["métallier", "charpentier métal"],
        "variations": ["serrurier métallier", "monteur de structures"]
    },
    
    "7215": {
        "titre": "Gréeurs et épisseurs de câbles",
        "description": "Ouvriers spécialisés dans la manipulation et l'épissure de câbles.",
        "mots_cles": [
            "gréeur", "épisseur", "câbleur",
            "câble", "gréement", "épissure", "levage",
            "manutention", "amarrage", "cordage", "filin"
        ],
        "mots_exclusifs": ["gréeur", "épisseur"],
        "synonymes": ["gréeur", "épisseur"],
        "variations": ["câbleur", "gréement"]
    },
    
    "7221": {
        "titre": "Forgerons, estampeurs et conducteurs de presses à forger",
        "description": "Forgerons qui façonnent le métal par forgeage et estampage.",
        "mots_cles": [
            "forgeron", "estampeur", "pressier",
            "forge", "estampage", "presse", "marteau pilon",
            "métal chaud", "enclume", "pièce forgée", "matricage"
        ],
        "mots_exclusifs": ["forgeron", "estampeur"],
        "synonymes": ["forgeron", "estampeur"],
        "variations": ["forge", "marteleur"]
    },
    
    "7222": {
        "titre": "Outilleurs et assimilés",
        "description": "Artisans qui fabriquent et ajustent des outils et des moules de précision.",
        "mots_cles": [
            "outilleur", "mouliste", "outilleur fraiseur",
            "outillage", "moule", "matrice", "calibre",
            "fabrication outil", "ajustage", "précision"
        ],
        "mots_exclusifs": ["outilleur", "mouliste"],
        "synonymes": ["outilleur", "mouliste"],
        "variations": ["modeleur", "outilleur-fraiseur"]
    },
    
    "7223": {
        "titre": "Régleurs et conducteurs de machines-outils",
        "description": "Ouvriers qui règlent et conduisent des machines-outils pour usiner des pièces.",
        "mots_cles": [
            "régleur", "conducteur machine-outil", "opérateur usinage",
            "machine-outil", "tour", "fraiseuse", "perceuse",
            "réglage", "usinage", "pièce mécanique", "CNC"
        ],
        "mots_exclusifs": ["régleur", "conducteur machine-outil"],
        "synonymes": ["régleur", "opérateur sur machine-outil"],
        "variations": ["tourneur", "fraiseur", "opérateur CNC"]
    },
    
    "7224": {
        "titre": "Meuleurs, polisseurs et affûteurs",
        "description": "Ouvriers qui meulent, polissent et affûtent des pièces et outils.",
        "mots_cles": [
            "meuleur", "polisseur", "affûteur",
            "meule", "polissage", "affûtage", "ponçage",
            "finition", "surface", "lame", "outil coupant"
        ],
        "mots_exclusifs": ["meuleur", "polisseur", "affûteur"],
        "synonymes": ["meuleur", "polisseur", "affûteur"],
        "variations": ["rectifieur", "émouleur"]
    },
    
    "7231": {
        "titre": "Mécaniciens et réparateurs de véhicules à moteur",
        "description": "Mécaniciens qui réparent et entretiennent les véhicules automobiles.",
        "mots_cles": [
            "mécanicien auto", "garagiste", "réparateur automobile",
            "automobile", "voiture", "véhicule", "moteur",
            "réparation", "entretien", "diagnostic", "panne",
            "vidange", "freins", "embrayage", "courroie",
            "garage", "atelier mécanique", "concession auto",
            "valise diagnostic", "pont élévateur"
        ],
        "mots_exclusifs": ["mécanicien auto", "garagiste"],
        "synonymes": ["mécanicien automobile", "garagiste"],
        "variations": ["technicien automobile", "mécano"]
    },
    
    "7232": {
        "titre": "Mécaniciens et réparateurs de moteurs d'avion",
        "description": "Mécaniciens spécialisés dans la maintenance et réparation des moteurs d'avion.",
        "mots_cles": [
            "mécanicien aéronautique", "technicien aéronautique",
            "mécanicien avion", "réparateur avion",
            "avion", "moteur avion", "réacteur", "aéronef",
            "maintenance aéronautique", "cellule", "systèmes bord",
            "aéroport", "hangar", "compagnie aérienne", "révision"
        ],
        "mots_exclusifs": ["mécanicien aéronautique", "technicien aéronautique"],
        "synonymes": ["mécanicien avion", "technicien de maintenance aéronautique"],
        "variations": ["mécanicien navigant", "aéromécanicien"]
    },
    
    "7233": {
        "titre": "Mécaniciens et réparateurs de machines agricoles et industrielles",
        "description": "Mécaniciens qui entretiennent et réparent les machines agricoles et industrielles.",
        "mots_cles": [
            "mécanicien agricole", "mécanicien industriel",
            "réparateur machines", "technicien maintenance",
            "machine agricole", "tracteur", "moissonneuse",
            "machine industrielle", "convoyeur", "pompe",
            "maintenance", "réparation", "dépannage", "usine"
        ],
        "mots_exclusifs": ["mécanicien agricole", "mécanicien industriel"],
        "synonymes": ["mécanicien de maintenance", "technicien de maintenance"],
        "variations": ["mécanicien poids lourds", "mécanicien engins"]
    },
    
    "7234": {
        "titre": "Réparateurs de bicyclettes et assimilés",
        "description": "Mécaniciens qui réparent et entretiennent les bicyclettes.",
        "mots_cles": [
            "réparateur vélo", "mécanicien cycle", "vélociste",
            "vélo", "bicyclette", "VTT", "cycle",
            "réparation", "pneu", "chaîne", "dérailleur",
            "freins", "roue", "rayon", "selle", "atelier vélo"
        ],
        "mots_exclusifs": ["réparateur vélo", "vélociste"],
        "synonymes": ["mécanicien cycles", "vélociste"],
        "variations": ["réparateur cycles", "technicien cycles"]
    },
    
    "7311": {
        "titre": "Mécaniciens-réparateurs d'instruments de précision",
        "description": "Artisans qui réparent et entretiennent des instruments de précision.",
        "mots_cles": [
            "horloger", "réparateur instruments", "mécanicien précision",
            "montre", "horloge", "instrument mesure", "optique",
            "précision", "micro-mécanique", "réparation", "étalonnage"
        ],
        "mots_exclusifs": ["horloger", "réparateur instruments"],
        "synonymes": ["horloger", "mécanicien de précision"],
        "variations": ["réparateur de montres", "micro-mécanicien"]
    },
    
    "7312": {
        "titre": "Facteurs et accordeurs d'instruments de musique",
        "description": "Artisans qui fabriquent, réparent et accordent des instruments de musique.",
        "mots_cles": [
            "facteur instruments", "luthier", "accordeur",
            "instrument musique", "piano", "violon", "guitare",
            "fabrication", "réparation", "accordage", "sonorité"
        ],
        "mots_exclusifs": ["luthier", "accordeur"],
        "synonymes": ["luthier", "facteur d'instruments"],
        "variations": ["accordeur de piano", "luthier guitare"]
    },
    
    "7313": {
        "titre": "Joailliers et orfèvres",
        "description": "Artisans qui fabriquent et réparent des bijoux et objets précieux.",
        "mots_cles": [
            "joaillier", "orfèvre", "bijoutier",
            "bijou", "or", "argent", "pierre précieuse",
            "fabrication", "réparation", "sertissage", "polissage",
            "création", "montre bijouterie"
        ],
        "mots_exclusifs": ["joaillier", "orfèvre", "bijoutier"],
        "synonymes": ["bijoutier", "orfèvre", "joaillier"],
        "variations": ["créateur de bijoux", "sertisseur"]
    },
    
    "7314": {
        "titre": "Potiers et assimilés (produits céramiques et abrasifs)",
        "description": "Artisans qui fabriquent des poteries et objets en céramique.",
        "mots_cles": [
            "potier", "céramiste", "tourneur",
            "argile", "terre", "céramique", "porcelaine",
            "glaçure", "émaillage", "tour", "cuisson", "four"
        ],
        "mots_exclusifs": ["potier", "céramiste"],
        "synonymes": ["céramiste", "potier"],
        "variations": ["tourneur", "émailleur"]
    },
    
    "7315": {
        "titre": "Souffleurs, mouleurs, tailleurs, meuleurs et polisseurs de verre",
        "description": "Artisans qui travaillent le verre par soufflage, moulage, taille et polissage.",
        "mots_cles": [
            "souffleur verre", "tailleur verre", "vitrailliste",
            "verre", "soufflage", "taille", "moulage",
            "meulage", "polissage", "vitrail", "cristal",
            "atelier verre", "four verre"
        ],
        "mots_exclusifs": ["souffleur verre", "vitrailliste"],
        "synonymes": ["verrier", "vitrailliste"],
        "variations": ["maître verrier", "souffleur de verre"]
    },
    
    "7316": {
        "titre": "Peintres d'enseignes, peintres-décorateurs et graveurs",
        "description": "Artisans qui réalisent des enseignes, décors peints et gravures.",
        "mots_cles": [
            "peintre enseigne", "peintre décorateur", "graveur",
            "enseigne", "lettrage", "décoration", "gravure",
            "pictural", "ornement", "lettre", "emblème"
        ],
        "mots_exclusifs": ["peintre enseigne", "graveur"],
        "synonymes": ["peintre en lettres", "graveur"],
        "variations": ["lettriste", "décorateur"]
    },
    
    "7317": {
        "titre": "Métiers de l'artisanat sur bois et sur des matériaux similaires",
        "description": "Artisans qui travaillent le bois pour créer des meubles et objets.",
        "mots_cles": [
            "ébéniste", "menuisier artisan", "sculpteur bois",
            "bois", "ébénisterie", "sculpture", "marqueterie",
            "meuble", "objet bois", "vernis", "finition"
        ],
        "mots_exclusifs": ["ébéniste", "sculpteur bois"],
        "synonymes": ["ébéniste", "menuisier d'art"],
        "variations": ["marqueteur", "sculpteur sur bois"]
    },
    
    "7318": {
        "titre": "Métiers de l'artisanat sur textile, sur cuir et sur des matériaux similaires",
        "description": "Artisans qui travaillent le textile et le cuir pour créer des objets.",
        "mots_cles": [
            "artisan textile", "maroquinier", "sellier",
            "textile", "cuir", "tissu", "maroquinerie",
            "sellerie", "broderie", "tapisserie", "couture"
        ],
        "mots_exclusifs": ["maroquinier", "sellier"],
        "synonymes": ["maroquinier", "sellier"],
        "variations": ["brodeur", "tapissier"]
    },
    
    "7319": {
        "titre": "Métiers de l'artisanat non classés ailleurs",
        "description": "Artisans dans divers domaines artisanaux non classés ailleurs.",
        "mots_cles": [
            "artisan divers", "créateur artisanal",
            "artisanat", "création", "fait main", "traditionnel"
        ],
        "mots_exclusifs": [],
        "synonymes": ["artisan d'art", "créateur"],
        "variations": ["artisan créateur", "maître artisan"]
    },
    
    "7321": {
        "titre": "Compositeurs et préparateurs en forme imprimante et assimilés",
        "description": "Techniciens qui préparent les documents pour l'impression.",
        "mots_cles": [
            "compositeur", "préparateur forme", "maquettiste",
            "composition", "maquette", "mise page", "pré-presse",
            "imprimerie", "typographie", "caractère"
        ],
        "mots_exclusifs": ["compositeur", "préparateur forme"],
        "synonymes": ["maquettiste", "opérateur pré-presse"],
        "variations": ["typographe", "metteur en pages"]
    },
    
    "7322": {
        "titre": "Imprimeurs",
        "description": "Ouvriers qui conduisent les presses à imprimer.",
        "mots_cles": [
            "imprimeur", "conducteur presse", "opérateur impression",
            "imprimerie", "presse", "offset", "numérique",
            "tirage", "encrage", "papier", "calibration"
        ],
        "mots_exclusifs": ["imprimeur", "conducteur presse"],
        "synonymes": ["conducteur de presse", "opérateur d'impression"],
        "variations": ["pressier", "imprimeur offset"]
    },
    
    "7323": {
        "titre": "Relieurs et assimiles",
        "description": "Artisans qui relient les livres et documents.",
        "mots_cles": [
            "relieur", "brocheur", "doreur",
            "reliure", "livre", "brochage", "couverture",
            "dos", "dorure", "assemblage", "finition"
        ],
        "mots_exclusifs": ["relieur", "brocheur"],
        "synonymes": ["relieur", "brocheur"],
        "variations": ["doreur", "brocheur"]
    },
    
    "7411": {
        "titre": "Electriciens du bâtiment et assimilés",
        "description": "Électriciens qui installent et dépannent les installations électriques dans les bâtiments.",
        "mots_cles": [
            "électricien bâtiment", "installateur électrique",
            "électricité", "câblage", "tableau électrique",
            "disjoncteur", "prise", "lumière", "installation",
            "normes", "schéma", "dépannage"
        ],
        "mots_exclusifs": ["électricien bâtiment"],
        "synonymes": ["électricien", "installateur électricien"],
        "variations": ["électricien d'équipement", "électricien tertiaire"]
    },
    
    "7412": {
        "titre": "Mécaniciens et ajusteurs d'appareils électriques",
        "description": "Mécaniciens spécialisés dans la réparation d'appareils électriques.",
        "mots_cles": [
            "mécanicien électrique", "ajusteur électrique",
            "appareil électrique", "moteur électrique",
            "générateur", "transformateur", "enroulement",
            "réparation", "maintenance", "diagnostic"
        ],
        "mots_exclusifs": ["mécanicien électrique", "ajusteur électrique"],
        "synonymes": ["électromécanicien", "réparateur électrique"],
        "variations": ["bobinier", "électromécanicien"]
    },
    
    "7413": {
        "titre": "Monteurs et réparateurs de lignes électriques",
        "description": "Ouvriers qui installent et maintiennent les lignes électriques aériennes ou souterraines.",
        "mots_cles": [
            "monteur lignes", "électricien réseaux", "lineman",
            "ligne électrique", "poteau", "câble", "haute tension",
            "raccordement", "maintenance", "sécurité", "nacelle"
        ],
        "mots_exclusifs": ["monteur lignes", "électricien réseaux"],
        "synonymes": ["monteur de lignes", "électricien de réseau"],
        "variations": ["ligneur", "électricien HT"]
    },
    
    "7421": {
        "titre": "Mécaniciens et réparateurs d'appareils électroniques",
        "description": "Techniciens qui réparent les équipements électroniques.",
        "mots_cles": [
            "technicien électronique", "réparateur électronique",
            "appareil électronique", "circuit imprimé", "composant",
            "carte", "diagnostic", "soudure", "oscilloscope"
        ],
        "mots_exclusifs": ["réparateur électronique", "technicien électronique"],
        "synonymes": ["électronicien", "technicien SAV électronique"],
        "variations": ["réparateur TV", "dépanneur électronique"]
    },
    
    "7422": {
        "titre": "Monteurs et réparateurs, technologies de l'information et des communications",
        "description": "Techniciens qui installent et réparent les équipements informatiques et de communication.",
        "mots_cles": [
            "technicien informatique", "réparateur ordinateur",
            "installateur réseau", "ordinateur", "serveur",
            "périphérique", "réseau", "installation", "dépannage"
        ],
        "mots_exclusifs": ["réparateur ordinateur", "installateur réseau"],
        "synonymes": ["technicien de maintenance informatique", "réparateur PC"],
        "variations": ["assembleur micro", "technicien SAV informatique"]
    },
    
    "7511": {
        "titre": "Bouchers, poissonniers et assimilés",
        "description": "Artisans qui préparent et vendent de la viande, charcuterie et poisson.",
        "mots_cles": [
            "boucher", "charcutier", "poissonnier",
            "viande", "poisson", "découpe", "préparation",
            "étal", "vente", "conservation", "hygiène"
        ],
        "mots_exclusifs": ["boucher", "charcutier", "poissonnier"],
        "synonymes": ["boucher", "charcutier", "poissonnier"],
        "variations": ["boucher-charcutier", "poissonnier-écailler"]
    },
    
    "7512": {
        "titre": "Boulangers, pâtissiers et confiseurs",
        "description": "Artisans qui fabriquent et vendent du pain, pâtisseries et confiseries.",
        "mots_cles": [
            "boulanger", "pâtissier", "confiseur",
            "pain", "viennoiserie", "pâtisserie", "gateau",
            "fournil", "cuisson", "pétrissage", "recette",
            "chocolatier", "bonbon", "confiserie"
        ],
        "mots_exclusifs": ["boulanger", "pâtissier", "confiseur"],
        "synonymes": ["boulanger", "pâtissier", "chocolatier"],
        "variations": ["boulanger-pâtissier", "chocolatier-confiseur"]
    },
    
    "7513": {
        "titre": "Fabricants des produits laitiers",
        "description": "Artisans qui fabriquent des produits laitiers (fromage, beurre, yaourts).",
        "mots_cles": [
            "fromager", "crémier", "laitier",
            "fromage", "lait", "beurre", "crème", "yaourt",
            "fabrication", "affinage", "transformation laitière"
        ],
        "mots_exclusifs": ["fromager", "crémier"],
        "synonymes": ["fromager", "crémier", "laitier"],
        "variations": ["affineur", "producteur laitier"]
    },
    
    "7514": {
        "titre": "Conserveurs de fruits, de légumes et assimilés",
        "description": "Ouvriers qui préparent et mettent en conserve des fruits et légumes.",
        "mots_cles": [
            "conserveur", "apprêteur alimentaire",
            "conserve", "fruit", "légume", "stérilisation",
            "mise en boîte", "conditionnement", "préparation"
        ],
        "mots_exclusifs": ["conserveur", "apprêteur alimentaire"],
        "synonymes": ["conserveur", "opérateur de conserverie"],
        "variations": ["stérilisateur", "conditionneur"]
    },
    
    "7515": {
        "titre": "Dégustateurs et classeurs de denrées alimentaires et de boissons",
        "description": "Professionnels qui évaluent la qualité des aliments et boissons par dégustation.",
        "mots_cles": [
            "dégustateur", "classeur alimentaire", "évaluateur",
            "dégustation", "qualité", "saveur", "arôme",
            "classification", "café", "vin", "thé", "aliment"
        ],
        "mots_exclusifs": ["dégustateur"],
        "synonymes": ["dégustateur", "goûteur"],
        "variations": ["œnologue", "expert en café"]
    },
    
    "7516": {
        "titre": "Métiers qualifiés de la préparation du tabac et de la fabrication des produits du tabac",
        "description": "Ouvriers qui préparent le tabac et fabriquent des produits du tabac.",
        "mots_cles": [
            "préparateur tabac", "fabricant cigare", "torréfacteur tabac",
            "tabac", "cigarette", "cigare", "torréfaction",
            "mélange", "conditionnement", "fabrication"
        ],
        "mots_exclusifs": ["préparateur tabac", "fabricant cigare"],
        "synonymes": ["ouvrier du tabac", "cigarier"],
        "variations": ["torréfacteur", "mélangeur"]
    },
    
    "7521": {
        "titre": "Métiers qualifiés du traitement du bois",
        "description": "Ouvriers qui préparent et traitent le bois brut.",
        "mots_cles": [
            "scieur", "débiteur bois", "traitement bois",
            "bois", "sciage", "débit", "traitement",
            "préservation", "séchage", "rabotage"
        ],
        "mots_exclusifs": ["scieur", "débiteur bois"],
        "synonymes": ["scieur", "débiteur"],
        "variations": ["opérateur de scierie", "raboteur"]
    },
    
    "7522": {
        "titre": "Ebénistes, menuisiers et assimilés",
        "description": "Artisans qui fabriquent des meubles et agencements en bois.",
        "mots_cles": [
            "ébéniste", "menuisier", "agenceur",
            "bois", "meuble", "menuiserie", "ébénisterie",
            "assemblage", "ponçage", "vernis", "finition"
        ],
        "mots_exclusifs": ["ébéniste"],
        "synonymes": ["ébéniste", "menuisier"],
        "variations": ["menuisier d'agencement", "fabricant de meubles"]
    },
    
    "7523": {
        "titre": "Régleurs et conducteurs de machines à bois",
        "description": "Ouvriers qui règlent et conduisent des machines de transformation du bois.",
        "mots_cles": [
            "conducteur machine bois", "opérateur usinage bois",
            "machine bois", "scie", "raboteuse", "moulurière",
            "réglage", "conduite", "production", "sécurité"
        ],
        "mots_exclusifs": ["conducteur machine bois"],
        "synonymes": ["opérateur sur machine à bois"],
        "variations": ["scieur", "raboteur"]
    },
    
    "7531": {
        "titre": "Tailleurs, couturiers, fourreurs, modistes et chapeliers",
        "description": "Artisans qui confectionnent des vêtements sur mesure.",
        "mots_cles": [
            "tailleur", "couturier", "fourreur", "modiste",
            "chapelier", "vêtement", "costume", "robe",
            "couture", "patron", "assemblage", "essayage"
        ],
        "mots_exclusifs": ["tailleur", "couturier", "modiste"],
        "synonymes": ["tailleur", "couturier", "modiste"],
        "variations": ["couturier sur mesure", "chapelier"]
    },
    
    "7532": {
        "titre": "Métiers qualifiés de la coupe de vêtements et assimilés",
        "description": "Ouvriers spécialisés dans la coupe des tissus pour la confection.",
        "mots_cles": [
            "coupeur", "premier main", "coupe vêtements",
            "coupe", "tissu", "patron", "gabarit",
            "préparation", "découpe", "confection"
        ],
        "mots_exclusifs": ["coupeur", "premier main"],
        "synonymes": ["coupeur", "technicien de coupe"],
        "variations": ["coupeur en confection", "coupeur industriel"]
    },
    
    "7533": {
        "titre": "Couseurs, brodeurs et assimilés",
        "description": "Ouvriers qui réalisent des coutures et broderies sur textile.",
        "mots_cles": [
            "couseur", "brodeur", "piqueur",
            "couture", "broderie", "piquage", "machine coudre",
            "ornement", "motif", "finition", "assemblage"
        ],
        "mots_exclusifs": ["couseur", "brodeur"],
        "synonymes": ["piqueur", "brodeur"],
        "variations": ["piqueur en confection", "brodeur à la machine"]
    },
    
    "7534": {
        "titre": "Tapissiers et assimilés",
        "description": "Artisans qui recouvrent et restaurent les sièges et éléments d'ameublement.",
        "mots_cles": [
            "tapissier", "garnisseur", "siège",
            "tapisserie", "ameublement", "fauteuil", "canapé",
            "garnissage", "tissu", "rembourrage", "restauration"
        ],
        "mots_exclusifs": ["tapissier", "garnisseur"],
        "synonymes": ["tapissier", "garnisseur de sièges"],
        "variations": ["tapissier d'ameublement", "tapissier-décorateur"]
    },
    
    "7535": {
        "titre": "Tanneurs, peaussiers et mégissiers",
        "description": "Ouvriers qui préparent et traitent les peaux pour le cuir.",
        "mots_cles": [
            "tanneur", "peaussier", "mégissier",
            "cuir", "peau", "tannage", "mégisserie",
            "préparation", "traitement", "teinture", "finition"
        ],
        "mots_exclusifs": ["tanneur", "peaussier", "mégissier"],
        "synonymes": ["tanneur", "mégissier"],
        "variations": ["corroyeur", "peaussier"]
    },
    
    "7536": {
        "titre": "Cordonniers et assimilés",
        "description": "Artisans qui fabriquent et réparent des chaussures.",
        "mots_cles": [
            "cordonnier", "bottier", "réparateur chaussures",
            "chaussure", "botte", "semelle", "talon",
            "réparation", "fabrication", "cuir", "ressemelage"
        ],
        "mots_exclusifs": ["cordonnier", "bottier"],
        "synonymes": ["cordonnier", "bottier"],
        "variations": ["réparateur de chaussures", "orthopédiste"]
    },
    
    "7541": {
        "titre": "Scaphandriers et plongeurs",
        "description": "Travailleurs qui effectuent des travaux sous l'eau.",
        "mots_cles": [
            "scaphandrier", "plongeur professionnel",
            "plongée", "scaphandre", "travaux sous-marins",
            "inspection", "réparation", "immersion", "fond"
        ],
        "mots_exclusifs": ["scaphandrier", "plongeur professionnel"],
        "synonymes": ["scaphandrier", "plongeur"],
        "variations": ["plongeur de chantier", "plongeur scaphandrier"]
    },
    
    "7542": {
        "titre": "Boutefeux",
        "description": "Ouvriers spécialisés dans le tir d'explosifs pour les mines et carrières.",
        "mots_cles": [
            "boutefeu", "artificier", "tireur mines",
            "explosif", "dynamite", "détonateur", "tir",
            "mine", "carrière", "démolition", "sécurité"
        ],
        "mots_exclusifs": ["boutefeu", "artificier", "tireur mines"],
        "synonymes": ["boutefeu", "artificier"],
        "variations": ["tireur de mine", "mineur boutefeu"]
    },
    
    "7543": {
        "titre": "Classeurs et essayeurs de produits (à l'exception des aliments et des boissons)",
        "description": "Ouvriers qui trient, classent et testent des produits non alimentaires.",
        "mots_cles": [
            "classeur", "essayeur", "contrôleur qualité",
            "tri", "classement", "essai", "test", "qualité",
            "produit", "inspection", "échantillon"
        ],
        "mots_exclusifs": ["classeur", "essayeur"],
        "synonymes": ["contrôleur qualité", "inspecteur"],
        "variations": ["testeur", "vérificateur"]
    },
    
    "7544": {
        "titre": "Fumigateurs et préposés au contrôle de la vermine et des mauvaises herbes",
        "description": "Agents qui traitent les infestations de nuisibles et mauvaises herbes.",
        "mots_cles": [
            "fumigateur", "dératiseur", "désinsectiseur",
            "fumigation", "vermine", "rongeur", "insecte",
            "mauvaise herbe", "pesticide", "traitement"
        ],
        "mots_exclusifs": ["fumigateur", "dératiseur", "désinsectiseur"],
        "synonymes": ["dératiseur", "désinsectiseur"],
        "variations": ["technicien 3D", "opérateur de traitement"]
    },
    
    "7549": {
        "titre": "Métiers qualifiés de l'industrie et de l'artisanat non classés ailleurs",
        "description": "Ouvriers et artisans qualifiés dans divers domaines non classés ailleurs.",
        "mots_cles": [
            "ouvrier qualifié", "artisan divers",
            "industrie", "artisanat", "qualifié", "spécialisé"
        ],
        "mots_exclusifs": [],
        "synonymes": ["ouvrier qualifié", "artisan"],
        "variations": ["technicien qualifié", "spécialiste"]
    },
    
    # ============================================
    # CODES 8xxx - CONDUCTEURS D'INSTALLATIONS ET DE MACHINES
    # ============================================
    
    "8111": {
        "titre": "Mineurs et conducteurs d'installations de mine",
        "description": "Mineurs qui extraient le charbon et les minerais dans les mines souterraines.",
        "mots_cles": [
            "mineur", "haveur", "boutefeu",
            "mine", "charbon", "minerai", "galerie",
            "extraction", "abattage", "soutènement", "front taille"
        ],
        "mots_exclusifs": ["mineur", "haveur"],
        "synonymes": ["mineur", "ouvrier mineur"],
        "variations": ["haveur", "abatteur"]
    },
    
    "8112": {
        "titre": "Conducteurs d'installations de préparation des minerais et de la roche",
        "description": "Opérateurs qui conduisent les installations de préparation des minerais.",
        "mots_cles": [
            "opérateur traitement minerai", "conducteur installation",
            "minerai", "roche", "concassage", "broyage",
            "criblage", "lavage", "séparation", "traitement"
        ],
        "mots_exclusifs": ["opérateur traitement minerai"],
        "synonymes": ["opérateur de traitement", "technicien minéralurgie"],
        "variations": ["concasseur", "broyeur"]
    },
    
    "8113": {
        "titre": "Foreurs, sondeurs de puits et assimilés",
        "description": "Ouvriers qui forent des puits pour l'extraction d'eau, pétrole ou gaz.",
        "mots_cles": [
            "foreur", "sondeur", "perforateur",
            "forage", "puits", "pétrole", "gaz", "eau",
            "sonde", "tige", "trépan", "profondeur"
        ],
        "mots_exclusifs": ["foreur", "sondeur"],
        "synonymes": ["foreur", "sondeur"],
        "variations": ["opérateur de forage", "driller"]
    },
    
    "8114": {
        "titre": "Conducteurs de machines à fabriquer du ciment, de la pierre et d'autres produits minéraux",
        "description": "Opérateurs qui conduisent les machines de fabrication de produits minéraux.",
        "mots_cles": [
            "opérateur cimenterie", "conducteur machine",
            "ciment", "pierre", "minéral", "broyeur",
            "four", "concasseur", "fabrication", "production"
        ],
        "mots_exclusifs": ["opérateur cimenterie"],
        "synonymes": ["opérateur de cimenterie", "conducteur d'installation"],
        "variations": ["broyeur", "fournier"]
    },
    
    "8121": {
        "titre": "Conducteurs d'installations de transformation et de traitement des métaux",
        "description": "Opérateurs qui conduisent les installations de transformation des métaux.",
        "mots_cles": [
            "opérateur métallurgie", "conducteur installation",
            "métal", "acier", "aluminium", "laminoir",
            "forge", "traitement thermique", "transformation"
        ],
        "mots_exclusifs": ["opérateur métallurgie"],
        "synonymes": ["opérateur de transformation", "conducteur de laminoir"],
        "variations": ["lamineur", "forgeur"]
    },
    
    "8122": {
        "titre": "Conducteurs d'installations de traitement superficiel des métaux",
        "description": "Opérateurs qui conduisent les installations de traitement de surface des métaux.",
        "mots_cles": [
            "opérateur traitement surface", "conducteur ligne",
            "traitement surface", "métal", "galvanisation",
            "peinture", "revêtement", "bain", "thermique"
        ],
        "mots_exclusifs": ["opérateur traitement surface"],
        "synonymes": ["opérateur de traitement de surface"],
        "variations": ["galvaniseur", "peintre industriel"]
    },
    
    "8131": {
        "titre": "Conducteurs d'installations et de machines de traitement chimique",
        "description": "Opérateurs qui conduisent des installations de traitement chimique.",
        "mots_cles": [
            "opérateur chimique", "conducteur installation",
            "traitement chimique", "réacteur", "mélange",
            "distillation", "filtration", "séchage"
        ],
        "mots_exclusifs": ["opérateur chimique"],
        "synonymes": ["opérateur de traitement chimique", "technicien chimique"],
        "variations": ["opérateur de réacteur", "distillateur"]
    },
    
    "8132": {
        "titre": "Conducteurs de machines pour la fabrication des produits photographiques",
        "description": "Opérateurs qui conduisent les machines de fabrication de produits photographiques.",
        "mots_cles": [
            "opérateur photo", "conducteur machine",
            "produit photographique", "film", "papier photo",
            "développement", "tirage", "émulsion"
        ],
        "mots_exclusifs": ["opérateur photo"],
        "synonymes": ["opérateur de laboratoire photo"],
        "variations": ["tireur photo", "développeur"]
    },
    
    "8141": {
        "titre": "Conducteurs de machines pour la fabrication des produits en caoutchouc",
        "description": "Opérateurs qui conduisent les machines de fabrication de produits en caoutchouc.",
        "mots_cles": [
            "opérateur caoutchouc", "conducteur machine",
            "caoutchouc", "pneu", "mélange", "calandrage",
            "extrusion", "moulage", "vulcanisation"
        ],
        "mots_exclusifs": ["opérateur caoutchouc"],
        "synonymes": ["opérateur sur machine caoutchouc"],
        "variations": ["mélangeur", "vulcanisateur"]
    },
    
    "8142": {
        "titre": "Conducteurs de machines pour la fabrication de produits en matières plastiques",
        "description": "Opérateurs qui conduisent les machines de fabrication de produits plastiques.",
        "mots_cles": [
            "opérateur plasturgie", "conducteur machine",
            "plastique", "matière plastique", "injection",
            "extrusion", "soufflage", "thermoformage"
        ],
        "mots_exclusifs": ["opérateur plasturgie"],
        "synonymes": ["opérateur sur machine plastique"],
        "variations": ["injecteur", "extrudeur", "souffleur"]
    },
    
    "8143": {
        "titre": "Conducteurs de machines de papeterie",
        "description": "Opérateurs qui conduisent les machines de fabrication du papier.",
        "mots_cles": [
            "opérateur papeterie", "conducteur machine",
            "papier", "carton", "pâte papier", "machine papier",
            "sèche", "calandrage", "bobinage", "coupe"
        ],
        "mots_exclusifs": ["opérateur papeterie"],
        "synonymes": ["conducteur de machine à papier", "ouvrier papetier"],
        "variations": ["tableur", "bobineur"]
    },
    
    "8151": {
        "titre": "Conducteurs de machines à préparer les fibres, à filer et à bobiner",
        "description": "Opérateurs qui conduisent les machines de préparation des fibres textiles.",
        "mots_cles": [
            "opérateur textile", "conducteur machine",
            "fibre", "filature", "bobinage", "fil",
            "cardage", "peignage", "étirage", "retordage"
        ],
        "mots_exclusifs": ["opérateur textile"],
        "synonymes": ["ouvrier de filature"],
        "variations": ["cardeur", "fileur", "bobineur"]
    },
    
    "8152": {
        "titre": "Conducteurs de métiers mécaniques à tisser et à tricoter",
        "description": "Opérateurs qui conduisent les métiers à tisser et à tricoter.",
        "mots_cles": [
            "tisserand", "tricoteur", "conducteur métier",
            "tissage", "tricotage", "métier tisser",
            "trame", "chaîne", "maille", "étoffe"
        ],
        "mots_exclusifs": ["tisserand", "tricoteur"],
        "synonymes": ["tisserand", "tricoteur"],
        "variations": ["tisseur", "mailleur"]
    },
    
    "8153": {
        "titre": "Conducteurs de machines à coudre",
        "description": "Opérateurs qui conduisent des machines à coudre industrielles.",
        "mots_cles": [
            "piqueur", "couturier machine", "opérateur couture",
            "machine coudre", "couture", "assemblage",
            "confection", "piqûre", "finition"
        ],
        "mots_exclusifs": ["piqueur"],
        "synonymes": ["piqueur en confection", "opérateur de machine à coudre"],
        "variations": ["piqueuse", "couturier industriel"]
    },
    
    "8154": {
        "titre": "Conducteurs de machines à blanchir, à teindre et à nettoyer les tissus",
        "description": "Opérateurs qui conduisent les machines de teinture et blanchiment des tissus.",
        "mots_cles": [
            "opérateur teinture", "conducteur machine",
            "teinture", "blanchiment", "nettoyage", "tissu",
            "bain", "colorant", "apprêt", "finition"
        ],
        "mots_exclusifs": ["opérateur teinture"],
        "synonymes": ["teinturier", "blanchisseur"],
        "variations": ["apprêteur", "ennoblisseur"]
    },
    
    "8155": {
        "titre": "Conducteurs de machines à préparer les fourrures et le cuir",
        "description": "Opérateurs qui conduisent les machines de préparation du cuir et des fourrures.",
        "mots_cles": [
            "opérateur cuir", "conducteur machine",
            "cuir", "fourrure", "préparation", "tannage",
            "mégisserie", "corroyage", "finition"
        ],
        "mots_exclusifs": ["opérateur cuir"],
        "synonymes": ["ouvrier du cuir", "mégissier"],
        "variations": ["tanneur", "corroyeur"]
    },
    
    "8156": {
        "titre": "Conducteurs de machines pour la fabrication des chaussures et assimilés",
        "description": "Opérateurs qui conduisent les machines de fabrication de chaussures.",
        "mots_cles": [
            "opérateur chaussure", "conducteur machine",
            "chaussure", "bottier", "machine chaussure",
            "montage", "piquage", "assemblage", "finition"
        ],
        "mots_exclusifs": ["opérateur chaussure"],
        "synonymes": ["ouvrier de la chaussure"],
        "variations": ["monteur de chaussures", "piqueur"]
    },
    
    "8157": {
        "titre": "Conducteurs de machines de blanchisserie",
        "description": "Opérateurs qui conduisent les machines en blanchisserie industrielle.",
        "mots_cles": [
            "conducteur machine blanchisserie", "opérateur pressing",
            "blanchisserie", "pressing", "laveuse", "sèche-linge",
            "repassage", "finition", "linge", "textile"
        ],
        "mots_exclusifs": ["conducteur machine blanchisserie"],
        "synonymes": ["ouvrier de blanchisserie", "conducteur de laveuse"],
        "variations": ["calandreur", "repasser"]
    },
    
    "8159": {
        "titre": "Conducteurs de machines pour la fabrication de produits textiles et d'articles en fourrure et en cuir, non classés ailleurs",
        "description": "Opérateurs de machines pour la fabrication de produits textiles et cuir divers.",
        "mots_cles": [
            "opérateur textile divers", "conducteur machine",
            "textile", "fourrure", "cuir", "fabrication"
        ],
        "mots_exclusifs": [],
        "synonymes": ["opérateur textile", "conducteur de machine textile"],
        "variations": ["ouvrier textile", "mécanicien textile"]
    },
    
    "8160": {
        "titre": "Conducteurs de machines pour la fabrication de denrées alimentaires et de produits connexes",
        "description": "Opérateurs qui conduisent les machines de fabrication de produits alimentaires.",
        "mots_cles": [
            "opérateur agroalimentaire", "conducteur machine",
            "agroalimentaire", "alimentaire", "machine alimentaire",
            "transformation", "conditionnement", "chaîne alimentaire",
            "conservation", "pasteurisation", "mélangeur", "broyeur"
        ],
        "mots_exclusifs": ["opérateur agroalimentaire"],
        "synonymes": ["opérateur de production alimentaire"],
        "variations": ["conditionneur", "conducteur de ligne"]
    },
    
    "8171": {
        "titre": "Conducteurs d'installations pour la fabrication du papier et de la pâte à papier",
        "description": "Opérateurs qui conduisent les installations de fabrication du papier.",
        "mots_cles": [
            "opérateur papeterie", "conducteur installation",
            "papier", "pâte papier", "fabrication",
            "machine papier", "sèche", "calandrage", "bobinage"
        ],
        "mots_exclusifs": ["opérateur papeterie"],
        "synonymes": ["conducteur de machine à papier"],
        "variations": ["tableur", "conducteur de sèche"]
    },
    
    "8172": {
        "titre": "Conducteurs d'installations pour le travail du bois",
        "description": "Opérateurs qui conduisent les installations de transformation du bois.",
        "mots_cles": [
            "opérateur bois", "conducteur installation",
            "bois", "scierie", "travail bois", "scie",
            "déroulage", "tranchage", "séchage", "traitement"
        ],
        "mots_exclusifs": ["opérateur bois"],
        "synonymes": ["opérateur en scierie"],
        "variations": ["scieur", "dérouleur"]
    },
    
    "8181": {
        "titre": "Conducteurs d'installations de verrerie et de céramique",
        "description": "Opérateurs qui conduisent les installations de fabrication du verre et de la céramique.",
        "mots_cles": [
            "opérateur verrerie", "conducteur installation",
            "verre", "céramique", "four verre", "moulage",
            "façonnage", "recuisson", "émaillage"
        ],
        "mots_exclusifs": ["opérateur verrerie"],
        "synonymes": ["ouvrier verrier", "ouvrier céramiste"],
        "variations": ["conducteur de four", "mouleur"]
    },
    
    "8182": {
        "titre": "Chauffeurs de machines à vapeur et de chaudières",
        "description": "Opérateurs qui conduisent les machines à vapeur et chaudières industrielles.",
        "mots_cles": [
            "chauffeur vapeur", "conducteur chaudière",
            "vapeur", "chaudière", "machine vapeur",
            "pression", "combustible", "alimentation", "sécurité"
        ],
        "mots_exclusifs": ["chauffeur vapeur", "conducteur chaudière"],
        "synonymes": ["chauffeur de chaudière", "conducteur de machine à vapeur"],
        "variations": ["chauffagiste", "opérateur chaudière"]
    },
    
    "8183": {
        "titre": "Conducteurs de machines d'emballage, d'embouteillage et d'étiquetage",
        "description": "Opérateurs qui conduisent les machines d'emballage et de conditionnement.",
        "mots_cles": [
            "opérateur conditionnement", "conducteur machine",
            "emballage", "embouteillage", "étiquetage",
            "conditionnement", "machine emballage", "chaîne emballage",
            "film", "carton", "bouteille", "étiquette"
        ],
        "mots_exclusifs": ["opérateur conditionnement"],
        "synonymes": ["opérateur de conditionnement", "conducteur de ligne"],
        "variations": ["encaisseur", "étiqueteur"]
    },
    
    "8189": {
        "titre": "Conducteurs de machines et d'installations fixes non classés ailleurs",
        "description": "Opérateurs de machines et installations fixes diverses.",
        "mots_cles": [
            "conducteur machine divers", "opérateur installation",
            "machine", "installation fixe", "conduite", "surveillance"
        ],
        "mots_exclusifs": [],
        "synonymes": ["opérateur de production", "conducteur d'installation"],
        "variations": ["technicien de ligne", "opérateur de machine"]
    },
    
    "8211": {
        "titre": "Monteurs en construction mécanique",
        "description": "Ouvriers qui assemblent des ensembles mécaniques.",
        "mots_cles": [
            "monteur mécanique", "assembleur", "ajusteur",
            "montage", "assemblage", "ajustage", "mécanique",
            "pièce", "sous-ensemble", "vissage", "contrôle"
        ],
        "mots_exclusifs": ["monteur mécanique", "assembleur"],
        "synonymes": ["monteur", "assembleur"],
        "variations": ["monteur-ajusteur", "monteur en mécanique"]
    },
    
    "8212": {
        "titre": "Monteurs d'appareils électriques et électroniques",
        "description": "Ouvriers qui assemblent des appareils électriques et électroniques.",
        "mots_cles": [
            "monteur électrique", "monteur électronique",
            "câblage", "appareil électrique", "carte électronique",
            "composant", "soudure", "assemblage", "test"
        ],
        "mots_exclusifs": ["monteur électrique", "monteur électronique"],
        "synonymes": ["câbleur", "monteur en électronique"],
        "variations": ["monteur-câbleur", "assembleur électronique"]
    },
    
    "8219": {
        "titre": "Monteurs et assembleurs non classés ailleurs",
        "description": "Monteurs et assembleurs dans divers secteurs non classés ailleurs.",
        "mots_cles": [
            "monteur divers", "assembleur divers",
            "montage", "assemblage", "ligne", "fabrication"
        ],
        "mots_exclusifs": [],
        "synonymes": ["monteur", "assembleur"],
        "variations": ["opérateur de montage", "monteur en série"]
    },
    
    "8311": {
        "titre": "Conducteurs de locomotives",
        "description": "Conducteurs qui pilotent des locomotives et trains.",
        "mots_cles": [
            "conducteur train", "mécanicien locomotive", "pilote train",
            "locomotive", "train", "chemin fer", "rail",
            "conduite", "signalisation", "sécurité"
        ],
        "mots_exclusifs": ["conducteur train", "mécanicien locomotive"],
        "synonymes": ["conducteur de train", "mécanicien de locomotive"],
        "variations": ["conducteur de locomotive", "pilote de train"]
    },
    
    "8312": {
        "titre": "Serre-freins, aiguilleurs et agents de manœuvre",
        "description": "Agents qui assurent les manœuvres ferroviaires et l'aiguillage.",
        "mots_cles": [
            "serre-freins", "aiguilleur", "agent manœuvre",
            "train", "rail", "aiguillage", "manœuvre",
            "wagon", "tri", "formation train"
        ],
        "mots_exclusifs": ["serre-freins", "aiguilleur"],
        "synonymes": ["aiguilleur", "agent de manœuvre"],
        "variations": ["manœuvre de triage", "agent d'aiguillage"]
    },
    
    "8321": {
        "titre": "Conducteurs de motocycles",
        "description": "Conducteurs professionnels de motocycles pour livraisons ou courses.",
        "mots_cles": [
            "motard", "conducteur moto", "coursier moto",
            "moto", "motocycle", "livraison", "course",
            "deux-roues", "casque", "permis moto"
        ],
        "mots_exclusifs": ["coursier moto"],
        "synonymes": ["coursier à moto", "livreur moto"],
        "variations": ["motard", "conducteur de motocyclette"]
    },
    
    "8322": {
        "titre": "Chauffeurs de taxi et conducteurs d'automobiles et de camionnettes",
        "description": "Chauffeurs qui transportent des personnes en voiture ou taxi.",
        "mots_cles": [
            "chauffeur taxi", "taxi", "VTC", "chauffeur voiture",
            "voiture", "automobile", "camionnette", "transport personnes",
            "course", "client", "prise charge"
        ],
        "mots_exclusifs": ["chauffeur taxi", "VTC"],
        "synonymes": ["chauffeur de taxi", "conducteur VTC"],
        "variations": ["chauffeur de voiture de tourisme", "chauffeur de camionnette"]
    },
    
    "8331": {
        "titre": "Conducteurs d'autobus et de tramways",
        "description": "Conducteurs de bus et tramways dans les transports publics.",
        "mots_cles": [
            "conducteur bus", "chauffeur autobus", "conducteur tramway",
            "bus", "autobus", "tramway", "transport public",
            "voyageur", "ligne", "arrêt", "horaire"
        ],
        "mots_exclusifs": ["conducteur bus", "conducteur tramway"],
        "synonymes": ["conducteur de bus", "chauffeur de tramway"],
        "variations": ["chauffeur de car", "conducteur de transport en commun"]
    },
    
    "8332": {
        "titre": "Conducteurs de poids lourds et de camions",
        "description": "Chauffeurs qui conduisent des poids lourds pour le transport de marchandises.",
        "mots_cles": [
            "chauffeur poids lourd", "routier", "conducteur camion",
            "poids lourd", "camion", "semi-remorque", "PL",
            "transport marchandises", "livraison", "longue distance",
            "permis C", "remorque", "fret", "autoroute"
        ],
        "mots_exclusifs": ["chauffeur poids lourd", "routier"],
        "synonymes": ["chauffeur routier", "conducteur de poids lourd"],
        "variations": ["conducteur de semi-remorque", "chauffeur longue distance"]
    },
    
    "8341": {
        "titre": "Conducteurs d'engins mobiles agricoles et forestiers",
        "description": "Conducteurs d'engins agricoles et forestiers.",
        "mots_cles": [
            "conducteur tracteur", "chauffeur engin agricole",
            "tracteur", "moissonneuse", "engin agricole",
            "forêt", "abatteuse", "débardeuse", "agriculture"
        ],
        "mots_exclusifs": ["conducteur tracteur"],
        "synonymes": ["conducteur d'engin agricole", "tractoriste"],
        "variations": ["moissonneur", "abatteur"]
    },
    
    "8342": {
        "titre": "Conducteurs d'engins de terrassement et de matériels similaires",
        "description": "Conducteurs d'engins de terrassement sur les chantiers.",
        "mots_cles": [
            "conducteur engin chantier", "pelleteur", "conducteur pelle",
            "pelle mécanique", "tractopelle", "bulldozer",
            "chargeuse", "niveleuse", "chantier", "terrassement",
            "TP", "travaux publics", "excavation"
        ],
        "mots_exclusifs": ["pelleteur", "conducteur pelle"],
        "synonymes": ["conducteur d'engins de chantier"],
        "variations": ["pelleteur", "conducteur de bulldozer", "chauffeur d'engin"]
    },
    
    "8343": {
        "titre": "Conducteurs de grues, d'engins de levage divers et de matériels similaires",
        "description": "Conducteurs de grues et engins de levage.",
        "mots_cles": [
            "grutier", "conducteur grue", "cariste",
            "grue", "chariot élévateur", "levage",
            "manutention", "charge lourde", "élingage",
            "portique", "grue mobile", "grue tour"
        ],
        "mots_exclusifs": ["grutier", "conducteur grue"],
        "synonymes": ["grutier", "conducteur de grue"],
        "variations": ["conducteur de grue mobile", "cariste"]
    },
    
    "8344": {
        "titre": "Conducteurs de chariots élévateurs",
        "description": "Caristes qui conduisent des chariots élévateurs en entrepôt.",
        "mots_cles": [
            "cariste", "conducteur chariot", "chariot élévateur",
            "gerbeur", "préparateur commandes", "entrepôt",
            "logistique", "palette", "stock", "caces"
        ],
        "mots_exclusifs": ["cariste"],
        "synonymes": ["cariste", "conducteur de chariot"],
        "variations": ["opérateur CACES", "conducteur de gerbeur"]
    },
    
    "8350": {
        "titre": "Matelots de pont et assimilés",
        "description": "Matelots qui effectuent les tâches de pont sur les navires.",
        "mots_cles": [
            "matelot", "marin", "pont", "navire",
            "bateau", "manœuvre", "entretien", "quart",
            "amarrage", "chargement", "déchargement"
        ],
        "mots_exclusifs": ["matelot"],
        "synonymes": ["matelot", "marin de pont"],
        "variations": ["homme de pont", "marin d'équipage"]
    },
    
    # ============================================
    # CODES 9xxx - PROFESSIONS ÉLÉMENTAIRES
    # ============================================
    
    "9111": {
        "titre": "Aides de ménage à domicile",
        "description": "Personnes qui effectuent le ménage et l'entretien chez des particuliers.",
        "mots_cles": [
            "femme ménage", "aide ménagère", "employé maison",
            "ménage", "domicile", "entretien", "propreté",
            "aspirateur", "serpillière", "poussière", "rangement"
        ],
        "mots_exclusifs": ["femme ménage", "aide ménagère"],
        "synonymes": ["aide ménagère", "femme de ménage"],
        "variations": ["employé de maison", "technicien de surface à domicile"]
    },
    
    "9112": {
        "titre": "Agents d'entretien dans les bureaux, les hôtels et autres établissements",
        "description": "Agents qui nettoient et entretiennent les locaux professionnels.",
        "mots_cles": [
            "agent entretien", "technicien surface", "nettoyeur",
            "nettoyage", "entretien", "bureau", "hôtel",
            "locaux", "sanitaires", "aspirateur", "balai"
        ],
        "mots_exclusifs": ["agent entretien", "technicien surface"],
        "synonymes": ["agent d'entretien", "technicien de surface"],
        "variations": ["nettoyeur", "employé de nettoyage"]
    },
    
    "9121": {
        "titre": "Laveurs et repasseurs de linge à la main",
        "description": "Personnes qui lavent et repassent le linge manuellement.",
        "mots_cles": [
            "laveur linge", "repasseur", "blanchisseur",
            "linge", "lavage", "repassage", "à la main",
            "textile", "vêtement", "fer repasser"
        ],
        "mots_exclusifs": ["laveur linge", "repasseur"],
        "synonymes": ["blanchisseur", "repasseur"],
        "variations": ["laveur", "repasser"]
    },
    
    "9122": {
        "titre": "Laveurs de véhicules",
        "description": "Laveurs qui nettoient les véhicules.",
        "mots_cles": [
            "laveur voiture", "nettoyeur auto", "agent lavage",
            "voiture", "véhicule", "lavage", "nettoyage",
            "station lavage", "karcher", "shampoing"
        ],
        "mots_exclusifs": ["laveur voiture"],
        "synonymes": ["laveur de voitures", "nettoyeur automobile"],
        "variations": ["préparateur auto", "agent de station de lavage"]
    },
    
    "9123": {
        "titre": "Laveurs de vitres",
        "description": "Nettoyeurs spécialisés dans le lavage des vitres.",
        "mots_cles": [
            "laveur vitres", "nettoyeur vitres", "agent lavage vitres",
            "vitre", "fenêtre", "nettoyage", "lave vitre",
            "raclette", "perche", "hauteur", "façade"
        ],
        "mots_exclusifs": ["laveur vitres"],
        "synonymes": ["laveur de vitres", "nettoyeur de vitres"],
        "variations": ["agent de nettoyage de façades"]
    },
    
    "9129": {
        "titre": "Autres nettoyeurs",
        "description": "Nettoyeurs dans divers contextes non classés ailleurs.",
        "mots_cles": [
            "nettoyeur divers", "agent nettoyage",
            "nettoyage", "propreté", "entretien"
        ],
        "mots_exclusifs": [],
        "synonymes": ["agent de nettoyage", "nettoyeur"],
        "variations": ["homme de ménage", "agent de propreté"]
    },
    
    "9211": {
        "titre": "Manoeuvres de l'agriculture",
        "description": "Manoeuvres qui effectuent des tâches manuelles en agriculture.",
        "mots_cles": [
            "manoeuvre agricole", "ouvrier agricole", "aide agricole",
            "agriculture", "champ", "récolte", "plantation",
            "travail manuel", "saisonnier", "récolte manuelle"
        ],
        "mots_exclusifs": ["manoeuvre agricole"],
        "synonymes": ["ouvrier agricole", "travailleur agricole"],
        "variations": ["saisonnier agricole", "aide agricole"]
    },
    
    "9212": {
        "titre": "Manoeuvres de l'élevage",
        "description": "Manoeuvres qui assistent les éleveurs dans les tâches quotidiennes.",
        "mots_cles": [
            "manoeuvre élevage", "aide éleveur", "ouvrier élevage",
            "élevage", "bétail", "soins", "alimentation",
            "nettoyage", "stabulation", "troupeau"
        ],
        "mots_exclusifs": ["manoeuvre élevage", "aide éleveur"],
        "synonymes": ["ouvrier d'élevage"],
        "variations": ["aide-berger", "aide-vacher"]
    },
    
    "9213": {
        "titre": "Manoeuvres de l'agriculture et de l'élevage",
        "description": "Manoeuvres qui travaillent à la fois en agriculture et élevage.",
        "mots_cles": [
            "ouvrier agricole", "manoeuvre polyvalent",
            "agriculture", "élevage", "mixte", "travaux divers",
            "saisonnier", "exploitation"
        ],
        "mots_exclusifs": [],
        "synonymes": ["ouvrier agricole polyvalent"],
        "variations": ["travailleur polyvalent en agriculture"]
    },
    
    "9214": {
        "titre": "Manoeuvres, cultures maraîchères et horticulture",
        "description": "Manoeuvres spécialisés dans les cultures maraîchères et horticoles.",
        "mots_cles": [
            "ouvrier maraîcher", "manoeuvre horticole",
            "maraîchage", "horticulture", "légume", "fruit",
            "plantation", "récolte", "serre", "plein champ"
        ],
        "mots_exclusifs": ["ouvrier maraîcher"],
        "synonymes": ["maraîcher", "ouvrier horticole"],
        "variations": ["saisonnier maraîcher", "aide-horticulteur"]
    },
    
    "9215": {
        "titre": "Manoeuvres forestiers",
        "description": "Manoeuvres qui travaillent en forêt.",
        "mots_cles": [
            "manoeuvre forestier", "ouvrier forestier", "bûcheron",
            "forêt", "bois", "abattage", "débardage",
            "plantation", "entretien forêt", "tronçonneuse"
        ],
        "mots_exclusifs": ["manoeuvre forestier"],
        "synonymes": ["ouvrier forestier", "bûcheron"],
        "variations": ["aide-bûcheron", "plantateur"]
    },
    
    "9216": {
        "titre": "Manoeuvres pêcheurs et aquaculteurs",
        "description": "Manoeuvres qui assistent les pêcheurs et aquaculteurs.",
        "mots_cles": [
            "manoeuvre pêche", "aide pêcheur", "ouvrier aquaculture",
            "pêche", "aquaculture", "bateau", "filet",
            "poisson", "coquillage", "élevage"
        ],
        "mots_exclusifs": ["manoeuvre pêche", "aide pêcheur"],
        "synonymes": ["aide-pêcheur", "ouvrier aquacole"],
        "variations": ["matelot de pêche", "aide-conchyliculteur"]
    },
    
    "9311": {
        "titre": "Manoeuvres des mines et des carrières",
        "description": "Manoeuvres qui travaillent dans les mines et carrières.",
        "mots_cles": [
            "manoeuvre mine", "ouvrier carrière",
            "mine", "carrière", "extraction", "concassage",
            "chargement", "travail manuel", "poussière"
        ],
        "mots_exclusifs": ["manoeuvre mine", "ouvrier carrière"],
        "synonymes": ["mineur", "ouvrier de carrière"],
        "variations": ["aide-mineur", "carrier"]
    },
    
    "9312": {
        "titre": "Manoeuvres de chantier de travaux publics",
        "description": "Manoeuvres sur les chantiers de travaux publics.",
        "mots_cles": [
            "manoeuvre TP", "ouvrier travaux publics",
            "chantier", "TP", "travaux publics", "terrassement",
            "voirie", "canalisation", "tranchée", "enrobé"
        ],
        "mots_exclusifs": ["manoeuvre TP"],
        "synonymes": ["ouvrier TP", "manœuvre de chantier"],
        "variations": ["aide de chantier TP", "ouvrier routier"]
    },
    
    "9313": {
        "titre": "Manoeuvres du bâtiment",
        "description": "Manoeuvres sur les chantiers du bâtiment.",
        "mots_cles": [
            "manoeuvre bâtiment", "aide maçon", "ouvrier chantier",
            "bâtiment", "chantier", "manutention", "gravats",
            "nettoyage chantier", "préparation", "brouette"
        ],
        "mots_exclusifs": ["manoeuvre bâtiment", "aide maçon"],
        "synonymes": ["manœuvre du bâtiment", "aide de chantier"],
        "variations": ["ouvrier non qualifié du bâtiment", "aide-ouvrier"]
    },
    
    "9321": {
        "titre": "Emballeurs à la main et autres manoeuvres des industries manufacturières",
        "description": "Manoeuvres qui emballent manuellement des produits en usine.",
        "mots_cles": [
            "emballeur", "conditionneur manuel", "manoeuvre usine",
            "emballage", "conditionnement", "manuel",
            "usine", "atelier", "colis", "carton"
        ],
        "mots_exclusifs": ["emballeur", "conditionneur manuel"],
        "synonymes": ["emballeur", "conditionneur"],
        "variations": ["opérateur de conditionnement", "ouvrier de conditionnement"]
    },
    
    "9329": {
        "titre": "Manoeuvres des industries manufacturières non classés ailleurs",
        "description": "Manoeuvres dans diverses industries manufacturières.",
        "mots_cles": [
            "manoeuvre industrie", "ouvrier usine",
            "industrie", "manufacture", "production",
            "travail manuel", "chaîne", "fabrication"
        ],
        "mots_exclusifs": [],
        "synonymes": ["ouvrier non qualifié", "manœuvre industriel"],
        "variations": ["agent de production", "opérateur de ligne"]
    },
    
    "9331": {
        "titre": "Conducteurs de véhicules à bras et à pédales",
        "description": "Conducteurs de véhicules mus par la force humaine.",
        "mots_cles": [
            "conducteur vélo", "cycliste", "vélo cargo",
            "véhicule bras", "véhicule pédale", "livraison",
            "course", "tricycle", "vélo", "pousse-pousse"
        ],
        "mots_exclusifs": ["conducteur vélo", "vélo cargo"],
        "synonymes": ["cycliste", "conducteur de triporteur"],
        "variations": ["coursier à vélo", "livreur à vélo"]
    },
    
    "9332": {
        "titre": "Conducteurs de véhicules et de machines à traction animale",
        "description": "Conducteurs de véhicules tirés par des animaux.",
        "mots_cles": [
            "conducteur charrette", "muletier", "charretier",
            "traction animale", "cheval", "âne", "mulet",
            "charrette", "chargement", "transport"
        ],
        "mots_exclusifs": ["muletier", "charretier"],
        "synonymes": ["charretier", "muletier"],
        "variations": ["conducteur de calèche", "bouvier"]
    },
    
    "9333": {
        "titre": "Manutentionnaires",
        "description": "Manutentionnaires qui chargent, déchargent et déplacent des marchandises.",
        "mots_cles": [
            "manutentionnaire", "agent manutention", "préparateur commandes",
            "manutention", "chargement", "déchargement",
            "port de charges", "palette", "colis", "entrepôt",
            "quai", "camion", "manutention manuelle"
        ],
        "mots_exclusifs": ["manutentionnaire", "préparateur commandes"],
        "synonymes": ["manutentionnaire", "agent de manutention"],
        "variations": ["préparateur de commandes", "quai man"]
    },
    
    "9334": {
        "titre": "Garnisseurs de rayons",
        "description": "Employés qui approvisionnent les rayons en magasin.",
        "mots_cles": [
            "garnisseur rayon", "employé libre-service", "approvisionneur",
            "rayon", "gondole", "marchandise", "étagère",
            "approvisionnement", "facing", "étiquetage"
        ],
        "mots_exclusifs": ["garnisseur rayon"],
        "synonymes": ["approvisionneur", "employé de libre-service"],
        "variations": ["metteur en rayon", "réassortisseur"]
    },
    
    "9411": {
        "titre": "Cuisiniers, restauration rapide",
        "description": "Cuisiniers qui préparent des plats simples et rapides dans la restauration rapide.",
        "mots_cles": [
            "cuisinier rapide", "cuisinier fast food", "commis restauration rapide",
            "préparateur repas rapides", "équipier fast food",
            "préparation repas", "cuisson rapide", "assemblage sandwichs",
            "fast food", "restauration rapide", "snack", "food truck",
            "friteuse", "grill"
        ],
        "mots_exclusifs": ["cuisinier rapide", "équipier fast food"],
        "synonymes": ["équipier de restauration rapide", "commis de cuisine rapide"],
        "variations": ["cuisinier de fast-food", "préparateur de hamburgers"]
    },
    
    "9412": {
        "titre": "Aides de cuisine",
        "description": "Aides qui assistent les cuisiniers en effectuant les tâches préparatoires et de nettoyage.",
        "mots_cles": [
            "aide cuisine", "plongeur", "commis débarras",
            "épluchage", "préparation légumes", "nettoyage cuisine",
            "vaisselle", "plonge", "batterie cuisine", "office"
        ],
        "mots_exclusifs": ["plongeur", "commis débarras"],
        "synonymes": ["aide de cuisine", "plongeur"],
        "variations": ["commis de cuisine", "apprenti cuisinier"]
    },
    
    "9510": {
        "titre": "Travailleurs des petits métiers des rues et assimilés",
        "description": "Travailleurs qui exercent de petits métiers dans la rue.",
        "mots_cles": [
            "cireur chaussures", "laveur vitres rue", "marchand ambulant",
            "petits métiers", "rue", "espace public", "service rue",
            "ambulant", "cireur", "laveur", "vendeur rue"
        ],
        "mots_exclusifs": ["cireur chaussures"],
        "synonymes": ["travailleur de rue"],
        "variations": ["cireur", "laveur de vitres ambulant"]
    },
    
    "9520": {
        "titre": "Vendeurs ambulants (à l'exception de l'alimentation)",
        "description": "Vendeurs qui vendent des produits non alimentaires dans la rue ou sur les marchés.",
        "mots_cles": [
            "vendeur ambulant", "marchand ambulant", "colporteur",
            "ambulant", "rue", "marché", "vente", "bibelot",
            "vêtement", "accessoire", "souvenir"
        ],
        "mots_exclusifs": ["colporteur"],
        "synonymes": ["marchand ambulant", "colporteur"],
        "variations": ["vendeur à la sauvette", "forain"]
    },
    
    "9611": {
        "titre": "Manoeuvres, enlèvement des ordures et matériel recyclable",
        "description": "Manoeuvres qui collectent les ordures et déchets recyclables.",
        "mots_cles": [
            "éboueur", "ripeur", "agent collecte déchets",
            "ordure", "déchet", "collecte", "benne",
            "poubelle", "recyclage", "nettoyage rue"
        ],
        "mots_exclusifs": ["éboueur", "ripeur"],
        "synonymes": ["éboueur", "ripeur"],
        "variations": ["agent de collecte", "conducteur de benne"]
    },
    
    "9612": {
        "titre": "Trieurs de déchets",
        "description": "Travailleurs qui trient les déchets pour le recyclage.",
        "mots_cles": [
            "trieur déchets", "agent tri", "valoriste",
            "déchet", "tri", "recyclage", "centre tri",
            "séparation", "matériau", "chaîne tri"
        ],
        "mots_exclusifs": ["trieur déchets", "valoriste"],
        "synonymes": ["agent de tri", "valoriste"],
        "variations": ["opérateur de centre de tri", "trieur manuel"]
    },
    
    "9613": {
        "titre": "Balayeurs et manoeuvres assimilés",
        "description": "Agents qui nettoient les rues et espaces publics.",
        "mots_cles": [
            "balayeur", "agent propreté", "nettoiement",
            "balayage", "rue", "voirie", "caniveau",
            "pelle", "balai", "trottoir", "espace public"
        ],
        "mots_exclusifs": ["balayeur"],
        "synonymes": ["balayeur", "agent de nettoiement"],
        "variations": ["cantonnier", "ouvrier de voirie"]
    },
    
    "9621": {
        "titre": "Messagers, porteurs de bagages et livreurs de colis",
        "description": "Messagers et livreurs qui transportent des colis et bagages.",
        "mots_cles": [
            "messager", "coursier", "livreur colis",
            "porteur bagages", "livraison", "colis", "course",
            "vélo", "moto", "piéton", "distribution"
        ],
        "mots_exclusifs": ["messager", "porteur bagages"],
        "synonymes": ["coursier", "livreur"],
        "variations": ["transporteur de colis", "bagagiste"]
    },
    
    "9622": {
        "titre": "Manoeuvres polyvalents",
        "description": "Manoeuvres qui effectuent diverses tâches simples non spécialisées.",
        "mots_cles": [
            "manoeuvre polyvalent", "homme toutes mains",
            "tâches diverses", "manutention", "nettoyage",
            "aide", "travaux simples", "polyvalence"
        ],
        "mots_exclusifs": ["manoeuvre polyvalent"],
        "synonymes": ["homme toutes mains", "factotum"],
        "variations": ["agent polyvalent", "ouvrier toutes mains"]
    },
    
    "9623": {
        "titre": "Encaisseurs de distributeurs automatiques à prépaiement et releveurs de compteurs",
        "description": "Agents qui relèvent les compteurs et encaissent les paiements des distributeurs.",
        "mots_cles": [
            "releveur compteurs", "collecteur monnayeurs",
            "compteur", "relevé", "distributeur", "monnayeur",
            "encaissement", "parcmètre", "eau", "gaz", "électricité"
        ],
        "mots_exclusifs": ["releveur compteurs"],
        "synonymes": ["releveur", "collecteur"],
        "variations": ["technicien de relevé", "agent de collecte"]
    },
    
    "9624": {
        "titre": "Porteurs d'eau et ramasseurs de bois de feu",
        "description": "Personnes qui transportent l'eau et ramassent le bois pour la subsistance.",
        "mots_cles": [
            "porteur eau", "ramasseur bois", "collecteur bois",
            "eau", "bois", "chauffage", "corvée", "traditionnel",
            "subsistance", "ramassage", "transport"
        ],
        "mots_exclusifs": ["porteur eau", "ramasseur bois"],
        "synonymes": ["porteur d'eau", "ramasseur de bois"],
        "variations": ["collecteur d'eau", "bois de chauffe"]
    },
    
    "9629": {
        "titre": "Professions élémentaires non classés ailleurs",
        "description": "Travailleurs effectuant des tâches élémentaires non classées ailleurs.",
        "mots_cles": [
            "profession élémentaire", "travailleur non qualifié",
            "tâches simples", "manœuvre", "aide"
        ],
        "mots_exclusifs": [],
        "synonymes": ["travailleur non qualifié"],
        "variations": ["aide polyvalent", "manœuvre"]
    },
    
    # ============================================
    # CODES 1xx - FORCES ARMÉES
    # ============================================
    
    "110": {
        "titre": "Officiers des forces armées",
        "description": "Officiers qui commandent des unités militaires.",
        "mots_cles": [
            "officier", "militaire", "armée",
            "commandement", "grade", "uniforme", "défense",
            "régiment", "bataillon", "opération militaire"
        ],
        "mots_exclusifs": ["officier"],
        "synonymes": ["officier militaire"],
        "variations": ["lieutenant", "capitaine", "commandant"]
    },
    
    "210": {
        "titre": "Sous-officiers des forces armées",
        "description": "Sous-officiers qui encadrent les militaires du rang.",
        "mots_cles": [
            "sous-officier", "militaire", "armée",
            "encadrement", "grade", "uniforme", "défense",
            "section", "peloton", "instruction"
        ],
        "mots_exclusifs": ["sous-officier"],
        "synonymes": ["sous-officier"],
        "variations": ["sergent", "adjudant"]
    },
    
    "310": {
        "titre": "Autres membres des forces armées",
        "description": "Militaires du rang et autres personnels des forces armées.",
        "mots_cles": [
            "militaire rang", "soldat", "marin", "aviateur",
            "armée", "service militaire", "uniforme",
            "combat", "opération", "défense"
        ],
        "mots_exclusifs": ["soldat", "militaire rang"],
        "synonymes": ["soldat", "militaire du rang"],
        "variations": ["caporal", "matelot", "aviateur"]
    }
}

# Alias pour la compatibilité avec votre classifieur
DICT_FINAL = DICT_FINAL
for code, data in DICT_FINAL.items():
    if 'mots_cles' in data and 'mots' not in data:
        data['mots'] = data['mots_cles']

# Exporter le dictionnaire
if __name__ == "__main__":
    print(f"📊 Dictionnaire contextuel géant généré avec {len(DICT_FINAL)} codes")
    print(f"📝 Exemple: 2341 - {DICT_FINAL['2341']['titre']}")