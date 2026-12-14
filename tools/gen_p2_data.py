#!/usr/bin/env python3
"""Données de contenu — pages P2 à créer (43 pages).

Format compact afin de rester lisible ; chaque page reçoit un contenu propre à son intention
(pas de duplication d'un même gabarit avec seul le nom remplacé).
"""

C_CONSTRUCTION = [("index.html", "Accueil"), ("assurances.html", "Assurances à comparer"), ("construction.html", "Assurance construction")]
C_RCPRO = [("index.html", "Accueil"), ("assurances.html", "Assurances à comparer"), ("responsabilite-civile-professionnelle.html", "Responsabilité civile professionnelle")]
C_MRP = [("index.html", "Accueil"), ("assurances.html", "Assurances à comparer"), ("assurance-multirisque-professionnelle.html", "Multirisque professionnelle")]
C_LOCAUX = [("index.html", "Accueil"), ("assurances.html", "Assurances à comparer"), ("locaux-biens-professionnels.html", "Locaux et biens professionnels")]
C_VEH = [("index.html", "Accueil"), ("assurances.html", "Assurances à comparer"), ("vehicules-professionnels-flotte.html", "Véhicules professionnels")]
C_BTP = [("index.html", "Accueil"), ("assurance-professionnels.html", "Votre métier"), ("btp.html", "Bâtiment et travaux publics")]
C_COMMERCES = [("index.html", "Accueil"), ("assurance-professionnels.html", "Votre métier"), ("commerces.html", "Commerce de proximité")]
C_HOTEL = [("index.html", "Accueil"), ("assurance-professionnels.html", "Votre métier"), ("hotellerie-restauration.html", "Hôtellerie et restauration")]
C_SERVICES = [("index.html", "Accueil"), ("assurance-professionnels.html", "Votre métier"), ("services-conseil.html", "Services, conseil et numérique")]
C_ENTREPRISE = [("index.html", "Accueil"), ("assurance-entreprise.html", "Votre entreprise")]
C_BESOINS = [("index.html", "Accueil"), ("besoins.html", "Votre besoin")]
C_CONSEILS = [("index.html", "Accueil"), ("comparatifs.html", "Conseils")]
C_INFO = [("index.html", "Accueil"), ("informations.html", "À propos et informations légales")]
C_ASSISTANCE = [("index.html", "Accueil"), ("assistance.html", "Aide et contact")]

P2 = {}

def page(**kw):
    return kw

# ---------------------------------------------------------------------------
# RC PRO — offres
# ---------------------------------------------------------------------------
P2["rc-exploitation.html"] = page(
    file="rc-exploitation.html", crumbs=C_RCPRO,
    title="RC exploitation : dommages causés par l’activité | ComparateurPro",
    desc="Responsabilité civile exploitation : dommages aux tiers causés par votre activité, vos locaux ou vos salariés. Périmètre, exclusions et points à vérifier.",
    eyebrow="RC PRO · OFFRE", h1="Responsabilité civile exploitation",
    lead="La responsabilité civile exploitation couvre les dommages corporels, matériels et immatériels causés à des tiers du fait de votre activité, de vos locaux ou de vos salariés. Elle se distingue de la RC professionnelle, centrée sur les erreurs de prestation.",
    hero_img="assets/business.webp",
    intro=("Exploitation et professionnelle : deux garanties complémentaires", "La RC exploitation vise les dommages liés au fonctionnement de l’entreprise (chute d’un client dans vos locaux, dommage causé par un salarié, incendie propagé au voisin). La RC professionnelle couvre les conséquences d’une erreur ou d’une omission dans votre prestation. Selon votre métier, vous avez besoin de l’une, de l’autre, ou des deux."),
    sections=[("01", "Ce que couvre généralement la RC exploitation", ["Dommages corporels, matériels et immatériels causés à des tiers", "Dommages causés par vos salariés dans l’exercice de leurs fonctions", "Dommages liés à vos locaux professionnels (selon le contrat)"], ["Plafonds par sinistre et par année", "Franchises et exclusions (fautes intentionnelles, amendes)", "Périmètre géographique et activités déclarées"]),
              ("02", "Questions à poser avant de comparer", ["Quelles activités sont déclarées au contrat ?", "Les dommages causés par des sous-traitants sont-ils couverts ?", "Quelle articulation avec la multirisque et la RC professionnelle ?"], None)],
    checklist=["Activité exacte et salariés exposés", "Locaux et accueil du public", "Contrats clients exigeant une RC", "Sous-traitants et intervenants"],
    faq=[("La RC exploitation est-elle obligatoire ?", "Elle n’est pas obligatoire en général pour tous les professionnels, mais souvent exigée par les donneurs d’ordre, les bailleurs ou la réglementation propre à certaines activités."),
         ("Quelle différence avec la RC professionnelle ?", "La RC exploitation couvre les dommages liés au fonctionnement de l’entreprise ; la RC professionnelle couvre les dommages immatériels nés d’une erreur ou d’une omission dans la prestation.")],
    related=[("responsabilite-civile-professionnelle.html", "Responsabilité civile professionnelle"), ("assurance-multirisque-professionnelle.html", "Multirisque professionnelle"), ("rc-dirigeants.html", "RC des dirigeants"), ("rc-medicale.html", "RC médicale")],
)

P2["rc-dirigeants.html"] = page(
    file="rc-dirigeants.html", crumbs=C_RCPRO,
    title="RC des dirigeants : responsabilité personnelle du dirigeant | ComparateurPro",
    desc="Responsabilité civile des dirigeants : fautes de gestion, dommages causés à l’entreprise ou aux tiers, garanties spécifiques et points à vérifier.",
    eyebrow="RC PRO · OFFRE", h1="Responsabilité civile des dirigeants",
    lead="Un dirigeant peut voir sa responsabilité personnelle engagée en raison d’une faute de gestion ou d’un dommage causé à l’entreprise ou à un tiers. La RC des dirigeants vise à couvrir les conséquences financières de ces mises en cause, dans les limites prévues au contrat.",
    hero_img="assets/droit.webp",
    intro=("Un risque personnel distinct de la responsabilité de l’entreprise", "La responsabilité de l’entreprise et celle de son dirigeant ne se confondent pas : une faute personnelle de gestion, un manquement aux obligations légales ou un dommage causé à un tiers peuvent être recherchés directement contre le dirigeant. Les contrats dédiés précisent les fautes couvertes, les plafonds et les exclusions."),
    sections=[("01", "Situations fréquemment concernées", ["Faute de gestion ayant causé un préjudice à l’entreprise ou à un tiers", "Manquement aux obligations légales ou réglementaires", "Réclamation d’un salarié, d’un associé ou d’un créancier (selon le contrat)"], ["Définition des fautes couvertes et exclusions", "Plafonds et franchises", "Articulation avec les garanties de l’entreprise et du groupe"]),
              ("02", "Critères de comparaison", ["Le contrat couvre-t-il les frais de défense ?", "Quelle articulation avec une RC professionnelle ou une assurance homme-clé ?", "Quelle est la durée de la garantie après la cessation des fonctions ?"], None)],
    checklist=["Statut et fonctions exercées (président, gérant, DG…)", "Structure juridique et actionnariat", "Litiges ou procédures en cours", "Garanties déjà souscrites par l’entreprise"],
    faq=[("La RC des dirigeants est-elle obligatoire ?", "Elle n’est pas obligatoire en général, mais elle est souvent recommandée en raison des risques personnels du dirigeant, notamment en cas de contentieux avec des tiers, des salariés ou des associés."),
         ("Couvre-t-elle les fautes intentionnelles ?", "Non, les fautes intentionnelles et les amendes ou sanctions pénales sont en principe exclues. Vérifiez les conditions générales.")],
    related=[("responsabilite-civile-professionnelle.html", "Responsabilité civile professionnelle"), ("responsabilite-dirigeant.html", "Responsabilité du dirigeant"), ("assurance-dirigeant.html", "Protection du dirigeant"), ("rc-exploitation.html", "RC exploitation")],
)

P2["rc-medicale.html"] = page(
    file="rc-medicale.html", crumbs=C_RCPRO,
    title="Responsabilité civile médicale des professionnels de santé | ComparateurPro",
    desc="Responsabilité civile médicale : professionnels de santé libéraux, obligations d’assurance, dommages aux patients et points de vigilance.",
    eyebrow="RC PRO · OFFRE", h1="Responsabilité civile médicale",
    lead="Les professionnels de santé libéraux exercent une activité à risque : la responsabilité civile médicale couvre les dommages causés aux patients dans le cadre de leur activité, dans les limites du contrat et des règles propres à chaque profession.",
    hero_img="assets/services.webp",
    intro=("Une obligation d’assurance pour de nombreuses professions de santé", "Plusieurs professions de santé ont l’obligation de s’assurer en responsabilité civile professionnelle ou médicale. Les contrats tiennent compte de la spécialité, des techniques pratiquées et du mode d’exercice (cabinet, clinique, remplacement)."),
    sections=[("01", "Spécificités des professions de santé", ["Spécialité et actes techniques réalisés", "Exercice libéral, en établissement ou en groupe", "Continuité de couverture en cas de cessation d’activité pour certains contrats"], ["Plafonds par sinistre et par année", "Franchises et exclusions", "Obligations réglementaires propres à la profession"]),
              ("02", "Points de vigilance", ["Déclarer précisément les actes et techniques pratiqués", "Vérifier la couverture des remplacements et des collaborateurs", "Conserver attestations et conditions générales"], None)],
    checklist=["Profession et spécialité", "Lieu et mode d’exercice", "Actes et techniques pratiqués", "Collaborateurs et remplaçants"],
    faq=[("L’assurance RC médicale est-elle obligatoire ?", "De nombreuses professions de santé ont une obligation d’assurance professionnelle prévue par leurs textes. Vérifiez votre réglementation et votre ordre professionnel."),
         ("Le contrat couvre-t-il les actes non déclarés ?", "Non : les garanties portent sur les activités et techniques déclarées. Toute évolution doit être signalée à l’assureur.")],
    related=[("assurance-infirmier-liberal.html", "Infirmier libéral"), ("assurance-notaire-liberal.html", "Notaire libéral"), ("responsabilite-civile-professionnelle.html", "Responsabilité civile professionnelle"), ("assurance-profession-liberale.html", "Professions libérales et santé")],
)

# ---------------------------------------------------------------------------
# MULTIRISQUE — offres
# ---------------------------------------------------------------------------
P2["perte-exploitation.html"] = page(
    file="perte-exploitation.html", crumbs=C_MRP,
    title="Perte d’exploitation : indemniser l’activité après un sinistre | ComparateurPro",
    desc="Perte d’exploitation en assurance professionnelle : perte de marge, frais supplémentaires, durée d’indemnisation et points à vérifier dans le contrat.",
    eyebrow="MULTIRISQUE · OFFRE", h1="Perte d’exploitation : quand le sinistre coûte au-delà des biens",
    lead="Après un incendie ou un dégât des eaux, la fermeture peut coûter plus cher que les dommages matériels. La perte d’exploitation vise à indemniser la perte de marge et les frais supplémentaires pendant la période d’interruption.",
    hero_img="assets/business.webp",
    intro=("Une garantie qui se prépare avant le sinistre", "L’indemnisation repose sur la marge brute assurée, la durée d’interruption et les frais supplémentaires engagés pour maintenir l’activité. Plus la reconstitution est rapide, plus l’indemnisation est courte : la vérification des valeurs et des modes de calcul est essentielle."),
    sections=[("01", "Ce que couvre la perte d’exploitation", ["Perte de marge brute pendant la période d’indemnisation", "Frais supplémentaires (location de locaux, de matériel)", "Frais de reconstitution de documents ou de données (selon le contrat)"], ["Choix de la marge brute assurée", "Délai de carence et durée maximale d’indemnisation", "Exclusions (fermeture administrative, défaut de clientèle)"]),
              ("02", "Comment l’évaluer", ["Calculer la marge brute à partir des comptes", "Estimer la durée de reconstruction ou de réinstallation", "Vérifier la cohérence des plafonds"], None)],
    checklist=["Chiffre d’affaires et marge brute", "Dépendance à un site unique ou à un équipement clé", "Durée estimée de reprise d’activité", "Frais supplémentaires prévisibles"],
    faq=[("La perte d’exploitation est-elle toujours incluse ?", "Non : c’est une garantie qui doit être souscrite ou étendue. Vérifiez l’avis d’échéance et les conditions générales."),
         ("Comment est calculée l’indemnisation ?", "En général à partir de la marge brute assurée et de la durée d’indemnisation définie au contrat ; les modalités précises dépendent du contrat.")],
    related=[("assurance-multirisque-professionnelle.html", "Multirisque professionnelle"), ("materiel-marchandises.html", "Matériel et marchandises"), ("locaux-biens-professionnels.html", "Locaux et biens professionnels"), ("prevention-risques.html", "Prévention des risques")],
)

P2["materiel-marchandises.html"] = page(
    file="materiel-marchandises.html", crumbs=C_MRP,
    title="Assurance matériel et marchandises : stocks, équipements | ComparateurPro",
    desc="Assurance du matériel et des marchandises professionnels : matériel, mobilier, stocks, valeurs et modes d’évaluation. Points à vérifier.",
    eyebrow="MULTIRISQUE · OFFRE", h1="Matériel et marchandises : assurer les biens mobiliers",
    lead="Machines, informatique, mobilier, outillage, stocks de marchandises ou de matières premières : l’assurance des biens mobiliers professionnels couvre les dommages subis par les équipements et les stocks dans les conditions du contrat.",
    hero_img="assets/business.webp",
    intro=("Bien évaluer pour bien indemniser", "La règle proportionnelle peut réduire l’indemnisation en cas de sous-assurance. La valeur assurée doit refléter le coût de remplacement ou de reconstruction, et les stocks être évalués à leur valeur maximale, pas à une moyenne."),
    sections=[("01", "Biens généralement couverts", ["Matériel, machines et outillage", "Mobilier et équipements informatiques", "Stocks, marchandises et matières premières"], ["Incendie, dégâts des eaux, vol, bris", "Franchise et plafond par sinistre", "Exclusions : usure, défaut d’entretien, pièces détachées"]),
              ("02", "Évaluer et déclarer", ["Inventaire et valeurs de remplacement", "Valeurs maximales en stock", "Biens loués ou confiés par des tiers"], None)],
    checklist=["Inventaire du matériel et des équipements", "Valeur de remplacement à neuf", "Valeurs maximales des stocks", "Biens appartenant à des tiers"],
    faq=[("Comment éviter la règle proportionnelle ?", "En déclarant des valeurs proches des valeurs réelles au moment du sinistre, et en actualisant régulièrement votre contrat."),
         ("Le matériel professionnel emporté est-il couvert ?", "Cela dépend du contrat : une extension est souvent nécessaire pour le matériel utilisé hors des locaux (chez les clients, à domicile, en déplacement).")],
    related=[("assurance-multirisque-professionnelle.html", "Multirisque professionnelle"), ("perte-exploitation.html", "Perte d’exploitation"), ("bureaux.html", "Assurance bureaux"), ("entrepot.html", "Assurance entrepôt")],
)

P2["usine-locaux-industriels.html"] = page(
    file="usine-locaux-industriels.html", crumbs=C_LOCAUX,
    title="Assurance usine et locaux industriels : risques majeurs | ComparateurPro",
    desc="Assurance des usines et locaux industriels : bâtiments, machines, stockage, risques climatiques et responsabilités. Analyse et points de vigilance.",
    eyebrow="LOCAUX PROFESSIONNELS · SITE INDUSTRIEL", h1="Assurance usine et locaux industriels",
    lead="Un site industriel concentre des valeurs importantes, des machines de production et des matières sensibles. L’assurance des locaux industriels exige une analyse technique des risques et des valeurs avant de définir les garanties.",
    hero_img="assets/business.webp",
    intro=("Des risques majeurs qui nécessitent une approche sur mesure", "Incendie, explosion, bris de machine, dégâts climatiques, atteinte à l’environnement : les assureurs attendent une description précise des activités, des matières utilisées et des dispositifs de prévention."),
    sections=[("01", "Risques propres aux sites industriels", ["Incendie, explosion et propagation aux voisins", "Bris de machines et perte de production", "Risques climatiques et naturels", "Atteint à l’environnement et responsabilité civile"], ["Description des procédés et matières", "Dispositifs de prévention et rapports de contrôle", "Valeurs en risque et plans de continuité"]),
              ("02", "Préparer le dossier d’assurance", ["Plan des locaux et zones de stockage", "Liste des équipements critiques", "Rapports de sécurité et conformité"], None)],
    checklist=["Plan et description des procédés", "Matières et produits dangereux", "Valeurs des bâtiments, machines et stocks", "Dispositifs de prévention et de secours"],
    faq=[("Faut-il des garanties spécifiques pour les machines ?", "Le bris de machine est souvent une garantie distincte ou une extension de la multirisque professionnelle. Vérifiez le périmètre (défaut de fonctionnement, casse d’outillage)."),
         ("Les sites classés sont-ils assurables comme les autres ?", "Les sites soumis à réglementation font l’objet d’obligations et d’une analyse spécifique ; des garanties financières ou assurances peuvent être exigées selon l’activité.")],
    related=[("industrie.html", "Métier : industrie"), ("locaux-biens-professionnels.html", "Locaux et biens professionnels"), ("responsabilite-environnementale.html", "Responsabilité environnementale"), ("entrepot.html", "Assurance entrepôt")],
)

P2["pno-professionnel.html"] = page(
    file="pno-professionnel.html", crumbs=C_LOCAUX,
    title="PNO professionnel : propriétaire non occupant bailleur | ComparateurPro",
    desc="Assurance PNO professionnel : bâtiment, perte de loyers, responsabilité du bailleur. Ce que couvre l’assurance propriétaire non occupant et points à vérifier.",
    eyebrow="LOCAUX PROFESSIONNELS · PROPRIÉTAIRE BAILLEUR", h1="Assurance propriétaire non occupant (PNO professionnel)",
    lead="Vous êtes propriétaire de locaux professionnels que vous louez : l’assurance PNO couvre le bâtiment et la responsabilité du bailleur, tandis que le locataire assure généralement ses propres biens et risques locatifs.",
    hero_img="assets/business.webp",
    intro=("Un rôle et des responsabilités distincts du locataire", "Le propriétaire bailleur reste responsable de la structure du bâtiment et de certains dommages vis-à-vis des tiers. L’assurance PNO couvre l’immeuble, peut prévoir la perte de loyers et complète les obligations d’assurance prévues par le bail."),
    sections=[("01", "Ce que couvre un contrat PNO", ["Bâtiment et éléments immobilisés par nature", "Perte de loyers ou de revenus locatifs (option)", "Responsabilité civile du propriétaire (selon le contrat)"], ["Répartition des obligations avec le locataire (bail)", "Exclusions et limites de la perte de loyers", "Coordination avec l’assurance du locataire"]),
              ("02", "Points de vigilance", ["Vérifier les obligations d’assurance inscrites dans le bail", "Demander les attestations du locataire", "Actualiser les valeurs de reconstruction"], None)],
    checklist=["Bail commercial et obligations d’assurance", "Valeur de reconstruction du bâtiment", "Loyers annuels à couvrir", "Garanties souscrites par le locataire"],
    faq=[("Le locataire doit-il s’assurer ?", "Le bail commercial impose souvent au locataire une assurance des risques locatifs et une responsabilité civile. Vérifiez les clauses et demandez les attestations."),
         ("La PNO couvre-t-elle les dégradations du locataire ?", "Cela dépend des garanties : les dommages causés par le locataire relèvent généralement de sa responsabilité. Le contrat PNO peut prévoir une garantie de recours ou une extension.")],
    related=[("locaux-biens-professionnels.html", "Locaux et biens professionnels"), ("local-commercial.html", "Assurance local commercial"), ("entrepot.html", "Assurance entrepôt"), ("assurance-multirisque-professionnelle.html", "Multirisque professionnelle")],
)

# ---------------------------------------------------------------------------
# CONSTRUCTION — offres
# ---------------------------------------------------------------------------
P2["tous-risques-chantier.html"] = page(
    file="tous-risques-chantier.html", crumbs=C_CONSTRUCTION,
    title="Tous risques chantier : couvrir l’ouvrage pendant les travaux | ComparateurPro",
    desc="Assurance tous risques chantier : dommages à l’ouvrage en construction, aux existants, aux tiers et aux matériaux. Qui la souscrit et points à vérifier.",
    eyebrow="CONSTRUCTION · OFFRE", h1="Assurance tous risques chantier",
    lead="Pendant les travaux, l’ouvrage en construction, les matériaux livrés et les existants voisins peuvent être endommagés. L’assurance tous risques chantier couvre ces dommages, indépendamment de la recherche d’une responsabilité.",
    hero_img="assets/business.webp",
    intro=("Une garantie de dommages, souscrite avant le démarrage", "Le tous risques chantier peut être souscrit par le maître d’ouvrage ou par un constructeur selon le marché. Il couvre les dommages matériels à l’ouvrage et aux matériaux pendant le chantier, et peut être étendu aux existants, aux engins et aux frais de déblaiement."),
    sections=[("01", "Ce que couvre généralement le TRC", ["Dommages à l’ouvrage en cours de construction", "Matériaux et matériels livrés sur chantier", "Dommages aux existants et aux tiers (selon les extensions)"], ["Qui souscrit le contrat et pour qui ?", "Plafonds et franchises", "Période de garantie et réception"]),
              ("02", "Articuler TRC et décennale", ["Le TRC couvre pendant les travaux ; la décennale couvre après réception", "Éviter les doublons ou les lacunes entre les contrats", "Déclarer les chantiers et les intervenants"], None)],
    checklist=["Nature et montant des travaux", "Ouvrage existant à rénover ou construire", "Intervenants et sous-traitants", "Planning et date de réception"],
    faq=[("Qui doit souscrire le tous risques chantier ?", "Cela dépend du montage contractuel : le maître d’ouvrage ou un constructeur peuvent le souscrire. Vérifiez les clauses du marché de travaux."),
         ("Le TRC remplace-t-il la décennale ?", "Non : le TRC couvre les dommages pendant les travaux, la décennale la responsabilité après réception. Les deux sont complémentaires.")],
    related=[("construction.html", "Assurance construction"), ("decennale.html", "Assurance décennale"), ("dommages-ouvrage.html", "Dommages-ouvrage"), ("btp.html", "Bâtiment et travaux publics")],
)

P2["dommages-ouvrage.html"] = page(
    file="dommages-ouvrage.html", crumbs=C_CONSTRUCTION,
    title="Assurance dommages-ouvrage : réparer avant de rechercher | ComparateurPro",
    desc="Assurance dommages-ouvrage : rôle du maître d’ouvrage, dommages couverts, délais de mise en jeu et points à vérifier avant l’ouverture du chantier.",
    eyebrow="CONSTRUCTION · OFFRE", h1="Assurance dommages-ouvrage",
    lead="Souscrite par le maître d’ouvrage avant le début des travaux, l’assurance dommages-ouvrage permet de financer les réparations des dommages de nature décennale sans attendre la recherche des responsabilités.",
    hero_img="assets/business.webp",
    intro=("Une assurance pour le maître d’ouvrage", "Le dommages-ouvrage garantit le paiement des travaux de réparation des dommages de nature décennale affectant l’ouvrage. L’assureur dispose ensuite d’un recours contre les constructeurs responsables. L’assurance est en principe souscrite avant l’ouverture du chantier."),
    sections=[("01", "Mécanisme et délais", ["Souscription avant le début des travaux pour les ouvrages concernés", "Déclaration du sinistre par le maître d’ouvrage", "Délais d’expertise et de positionnement de l’assureur encadrés par le Code des assurances"], ["Dommages de nature décennale", "Travaux de réparation pris en charge", "Recours ultérieur contre les constructeurs"]),
              ("02", "Points à vérifier", ["Champ des travaux couverts et exclusions", "Plafonds et franchises", "Coordination avec les assurances des constructeurs"], None)],
    checklist=["Description des travaux et du maître d’ouvrage", "Date prévue d’ouverture du chantier", "Liste des constructeurs et attestations", "Plafonds à définir selon le montant des travaux"],
    faq=[("Qui souscrit le dommages-ouvrage ?", "Le maître d’ouvrage, avant l’ouverture du chantier, pour les travaux concernés par l’obligation légale."),
         ("Que se passe-t-il si aucun dommages-ouvrage n’a été souscrit ?", "Le maître d’ouvrage peut être exposé à des difficultés de réparation et des sanctions prévues par les textes. Vérifiez votre situation avec un professionnel.")],
    related=[("construction.html", "Assurance construction"), ("decennale.html", "Assurance décennale"), ("tous-risques-chantier.html", "Tous risques chantier"), ("btp.html", "Bâtiment et travaux publics")],
)

# ---------------------------------------------------------------------------
# VÉHICULES PRO — offres
# ---------------------------------------------------------------------------
P2["auto-utilitaire.html"] = page(
    file="auto-utilitaire.html", crumbs=C_VEH,
    title="Assurance auto et utilitaire professionnel | ComparateurPro",
    desc="Assurance voiture et utilitaire professionnel : responsabilité civile obligatoire, garanties optionnelles, usage professionnel et points à vérifier.",
    eyebrow="VÉHICULES PROFESSIONNELS · OFFRE", h1="Assurance auto et utilitaire professionnel",
    lead="Voiture de service, camionnette ou utilitaire : la responsabilité civile du véhicule est obligatoire. Les garanties optionnelles (vol, bris de glace, tous risques) et la couverture de l’usage professionnel complètent le socle obligatoire.",
    hero_img="assets/business.webp",
    intro=("Un usage professionnel à déclarer", "Le véhicule peut servir pour des tournées, des livraisons ou le transport de matériel. L’usage déclaré, le conducteur principal et le nombre de conducteurs influencent les conditions et garanties."),
    sections=[("01", "Garanties à examiner", ["Responsabilité civile (obligatoire)", "Vol, incendie, bris de glace (option)", "Assurance tous risques et assistance"], ["Usage déclaré et conducteurs autorisés", "Valeur du véhicule et franchise", "Exclusions en cas d’usage non déclaré"]),
              ("02", "Utilitaire aménagé et matériel transporté", ["Le matériel professionnel transporté n’est pas couvert par l’assurance du véhicule", "Une garantie des biens transportés peut être nécessaire", "Vérifier les limites de poids et de chargement"], None)],
    checklist=["Véhicule, valeur et usage", "Conducteurs et fréquence d’utilisation", "Matériel ou marchandises transportés", "Garanties déjà couvertes par d’autres contrats"],
    faq=[("L’assurance auto personnelle suffit-elle ?", "Non : un usage professionnel non déclaré peut être exclu ou limiter les garanties. Déclarez l’usage réel à l’assureur."),
         ("Le matériel dans l’utilitaire est-il couvert ?", "En général pas par l’assurance auto : vérifiez une garantie dédiée pour les biens transportés ou une extension de la multirisque.")],
    related=[("vehicules-professionnels-flotte.html", "Véhicules professionnels et flotte"), ("flotte-automobile.html", "Flotte automobile"), ("marchandises-transportees.html", "Marchandises transportées"), ("materiel-marchandises.html", "Matériel et marchandises")],
)

P2["flotte-automobile.html"] = page(
    file="flotte-automobile.html", crumbs=C_VEH,
    title="Assurance flotte automobile : gérer un parc de véhicules | ComparateurPro",
    desc="Assurance flotte automobile : gestion d’un parc de véhicules, garanties homogènes, sinistralité, véhicules loués ou en leasing et points à vérifier.",
    eyebrow="VÉHICULES PROFESSIONNELS · OFFRE", h1="Assurance flotte automobile",
    lead="Dès que l’entreprise gère plusieurs véhicules, une assurance flotte permet de regrouper les contrats, d’homogénéiser les garanties et de suivre la sinistralité de l’ensemble du parc.",
    hero_img="assets/services.webp",
    intro=("Un contrat cadre pour plusieurs véhicules", "Le contrat flotte fixe un socle commun de garanties pour les véhicules du parc, avec des formules modulables. Il exige un inventaire à jour et une gestion rigoureuse des véhicules qui entrent ou sortent du parc."),
    sections=[("01", "Fonctionnement de la flotte", ["Un contrat unique pour plusieurs véhicules", "Formules par catégorie de véhicules", "Gestion des entrées et sorties du parc"], ["Inventaire et mise à jour des véhicules", "Sinistralité du parc et franchises", "Véhicules loués, en leasing ou mis à disposition"]),
              ("02", "Critères de comparaison", ["Garanties par catégorie de véhicule", "Assistance, véhicule de remplacement", "Services de gestion et de prévention"], None)],
    checklist=["Inventaire des véhicules et valeurs", "Conducteurs et usage", "Sinistralité des 3 dernières années", "Durée des contrats et échéances"],
    faq=[("À partir de combien de véhicules une flotte est-elle pertinente ?", "Dès que la gestion de plusieurs contrats devient complexe ; les assureurs ont leurs propres seuils. Un contrat flotte peut être utile à partir de quelques véhicules."),
         ("Les véhicules en leasing sont-ils inclus ?", "Oui, en général, avec des conditions spécifiques : le propriétaire du véhicule et le locataire peuvent avoir des intérêts distincts à assurer.")],
    related=[("vehicules-professionnels-flotte.html", "Véhicules professionnels et flotte"), ("auto-utilitaire.html", "Auto et utilitaire professionnel"), ("transport-logistique.html", "Transport et logistique"), ("taxi-vtc.html", "Taxi et VTC")],
)

P2["marchandises-transportees.html"] = page(
    file="marchandises-transportees.html", crumbs=C_VEH,
    title="Assurance marchandises transportées : biens en transit | ComparateurPro",
    desc="Assurance des marchandises transportées : biens pendant le transport, envois, limites, responsabilité du transporteur et points à vérifier.",
    eyebrow="VÉHICULES PROFESSIONNELS · OFFRE", h1="Assurance des marchandises transportées",
    lead="Des marchandises confiées à un transporteur ou expédiées par vos soins peuvent être endommagées, volées ou perdues pendant le transport. L’assurance des marchandises transportées couvre les biens pendant le transit, dans les limites du contrat.",
    hero_img="assets/business.webp",
    intro=("Distinguer l’assurance du véhicule et celle des marchandises", "L’assurance auto couvre le véhicule, pas son contenu professionnel. Les marchandises transportées peuvent être couvertes par une garantie dédiée (pour compte propre ou pour compte de tiers), avec des limites par envoi et par année."),
    sections=[("01", "Ce que couvre la garantie", ["Dommages, vol et pertes pendant le transport", "Limites par envoi, par véhicule et par année", "Extensions : chargement, déchargement, entreposage temporaire"], ["Nature des marchandises et valeurs", "Moyens de transport et trajets", "Exclusions (emballage insuffisant, produits interdits)"]),
              ("02", "Transporteur ou chargeur : qui assure quoi ?", ["La responsabilité du transporteur est souvent limitée", "Le chargeur peut souscrire pour compte de qui il appartiendra", "Vérifier les clauses des contrats de transport"], None)],
    checklist=["Nature et valeur des marchandises", "Fréquence et destination des envois", "Transporteurs et sous-traitants", "Conditions d’emballage et de chargement"],
    faq=[("Le transporteur est-il responsable de mes marchandises ?", "Sa responsabilité est encadrée et souvent plafonnée. Une assurance ad valorem ou pour compte de qui il appartiendra peut couvrir le complément."),
         ("Les marchandises sont-elles couvertes pendant l’entreposage ?", "En général seulement pour un entreposage temporaire lié au transport, dans les limites du contrat.")],
    related=[("vehicules-professionnels-flotte.html", "Véhicules professionnels et flotte"), ("transport-logistique.html", "Transport et logistique"), ("materiel-marchandises.html", "Matériel et marchandises"), ("assurance-credit.html", "Assurance-crédit")],
)

# ---------------------------------------------------------------------------
# BTP — métiers P2
# ---------------------------------------------------------------------------
P2["plombier.html"] = page(
    file="plombier.html", crumbs=C_BTP, title="Assurance plombier-chauffagiste : décennale et responsabilité | ComparateurPro",
    desc="Assurances du plombier-chauffagiste : décennale, responsabilité civile, dégâts des eaux, véhicule et protection du dirigeant.",
    eyebrow="BTP · MÉTIER", h1="Assurances du plombier-chauffagiste",
    lead="Le plombier-chauffagiste intervient sur des installations d’eau et de chauffage où un défaut d’étanchéité ou de raccordement peut causer des dégâts importants. La décennale et la responsabilité civile sont au cœur de sa protection.",
    hero_img="assets/business.webp",
    intro=("Un métier exposé aux dégâts des eaux et aux malfaçons", "Les sinistres les plus fréquents concernent les fuites, les raccordements, les chaudières et les réseaux encastrés. Déclarer précisément les activités (plomberie, chauffage, climatisation, énergies renouvelables) conditionne la couverture."),
    sections=[("01", "Protections prioritaires", ["Responsabilité civile décennale (activités de construction déclarées)", "Responsabilité civile professionnelle et exploitation", "Multirisque pour l’atelier, le véhicule et le matériel"], ["Activités et techniques déclarées", "Sous-traitance et intérim", "Chantiers de rénovation"]),
              ("02", "Points de vigilance", ["Pompes à chaleur et énergies renouvelables : activités spécifiques", "Attestation décennale à jour pour les devis", "Garantie des dégâts causés aux existants"], None)],
    checklist=["Activités et techniques réellement exercées", "Chiffre d’affaires et sinistralité", "Véhicule et matériel", "Sous-traitants et salariés"],
    faq=[("Le plombier doit-il une décennale ?", "Oui pour les activités de construction relevant de la loi (travaux de bâtiment), avant l’ouverture du chantier. Vérifiez les activités déclarées à votre assureur."),
         ("Une intervention de dépannage est-elle couverte ?", "La responsabilité civile professionnelle et exploitation peut couvrir les dommages causés pendant une intervention ; vérifiez les activités déclarées.")],
    related=[("btp.html", "Bâtiment et travaux publics"), ("decennale.html", "Assurance décennale"), ("electricien.html", "Électricien"), ("macon.html", "Maçon")],
)

P2["electricien.html"] = page(
    file="electricien.html", crumbs=C_BTP, title="Assurance électricien : décennale, incendie et responsabilités | ComparateurPro",
    desc="Assurances de l’électricien : responsabilité décennale, risque incendie lié aux installations, responsabilité civile et protection du dirigeant.",
    eyebrow="BTP · MÉTIER", h1="Assurances de l’électricien",
    lead="Une installation électrique défectueuse peut provoquer un incendie ou des dommages corporels. L’électricien doit vérifier la couverture de ses activités, notamment la décennale pour les travaux de bâtiment et la responsabilité civile pour les interventions.",
    hero_img="assets/business.webp",
    intro=("Un risque incendie directement lié au métier", "Les installations, tableaux, câblages et équipements peuvent être à l’origine d’un sinistre. Les contrats tiennent compte des activités déclarées (installation, rénovation, domotique, photovoltaïque) et des habilitations."),
    sections=[("01", "Protections prioritaires", ["Responsabilité civile décennale pour les travaux de bâtiment", "Responsabilité civile professionnelle et exploitation", "Multirisque pour l’atelier, le véhicule et le matériel"], ["Activités déclarées et techniques", "Habilitations et conformité des installations", "Sous-traitance"],),
              ("02", "Points de vigilance", ["Photovoltaïque et bornes de recharge : activités spécifiques", "Conserver les attestations de conformité", "Vérifier la couverture des dommages aux existants"], None)],
    checklist=["Activités et techniques exercées", "Habilitations et attestations", "Véhicule et matériel", "Chantiers types et sinistralité"],
    faq=[("L’électricien est-il soumis à la décennale ?", "Pour les travaux de bâtiment relevant de la loi, oui. Les interventions d’entretien ou de dépannage relèvent davantage de la responsabilité civile professionnelle."),
         ("Le photovoltaïque est-il couvert ?", "Seulement si cette activité est déclarée au contrat. Vérifiez avant tout chantier.")],
    related=[("btp.html", "Bâtiment et travaux publics"), ("decennale.html", "Assurance décennale"), ("plombier.html", "Plombier-chauffagiste"), ("macon.html", "Maçon")],
)

P2["macon.html"] = page(
    file="macon.html", crumbs=C_BTP, title="Assurance maçon : décennale, chantiers et responsabilités | ComparateurPro",
    desc="Assurances du maçon : responsabilité décennale, dommages aux ouvrages et aux existants, responsabilité civile, prévoyance et véhicules.",
    eyebrow="BTP · MÉTIER", h1="Assurances du maçon",
    lead="Le maçon intervient sur les structures, les fondations et le gros œuvre : les dommages peuvent compromettre la solidité de l’ouvrage. La décennale est obligatoire avant l’ouverture du chantier et doit couvrir précisément les techniques utilisées.",
    hero_img="assets/business.webp",
    intro=("Un métier physique exposé à des sinistres lourds", "Erreur de dosage, défaut de fondation, affaissement, fissures structurelles : les conséquences peuvent être coûteuses et apparaître plusieurs années après les travaux. L’activité est également accidentogène et impose une réflexion sur la prévoyance."),
    sections=[("01", "Protections prioritaires", ["Responsabilité civile décennale", "Responsabilité civile exploitation et dommages aux existants", "Prévoyance du dirigeant et prévoyance collective des salariés"], ["Techniques déclarées (gros œuvre, rénovation, ravalement…)", "Sous-traitance et intérim", "Matériel et engins de chantier"]),
              ("02", "Points de vigilance", ["Chantiers en copropriété et existants voisins", "Relevé de l’état des lieux avant travaux", "Attestation à jour pour chaque devis"], None)],
    checklist=["Techniques et activités exercées", "Chiffre d’affaires et sinistralité", "Salariés, intérimaires et sous-traitants", "Engins et véhicules"],
    faq=[("Le maçon doit-il aussi assurer ses engins ?", "Les véhicules et engins automoteurs doivent être assurés ; les dommages au matériel de chantier peuvent être couverts par la multirisque ou une garantie dédiée."),
         ("Quelle prévoyance pour un maçon ?", "Les accidents du travail et de la vie privée sont fréquents ; une prévoyance adaptée peut prévoir des indemnités journalières et une rente en cas d’invalidité.")],
    related=[("btp.html", "Bâtiment et travaux publics"), ("decennale.html", "Assurance décennale"), ("plombier.html", "Plombier-chauffagiste"), ("electricien.html", "Électricien")],
)

P2["peintre.html"] = page(
    file="peintre.html", crumbs=C_BTP, title="Assurance peintre en bâtiment : décennale et responsabilité | ComparateurPro",
    desc="Assurances du peintre en bâtiment : décennale selon les travaux, responsabilité civile, dommages aux biens confiés et protection du dirigeant.",
    eyebrow="BTP · MÉTIER", h1="Assurances du peintre en bâtiment",
    lead="Travaux de peinture, revêtements, ravalement : les dommages liés à la préparation des supports, à l’application ou aux éclaboussures peuvent être fréquents. Le périmètre de la décennale et de la responsabilité civile dépend des travaux réalisés.",
    hero_img="assets/business.webp",
    intro=("Tous les travaux de peinture ne relèvent pas de la décennale", "Les travaux de peinture décorative pris isolément peuvent relever de la responsabilité civile professionnelle, tandis que les travaux participant à la construction ou à la rénovation lourde relèvent de la décennale. Vérifiez avec votre assureur la qualification de vos activités."),
    sections=[("01", "Protections à examiner", ["Responsabilité civile professionnelle et exploitation", "Responsabilité civile décennale lorsque les travaux de bâtiment sont concernés", "Multirisque pour le matériel, le véhicule et les biens confiés"], ["Qualification exacte des travaux", "Biens confiés ou lieux d’intervention", "Sous-traitance"]),
              ("02", "Points de vigilance", ["Protection des surfaces et du mobilier lors des travaux", "État des lieux avant intervention", "Vérifier les exclusions applicables aux dommages esthétiques"], None)],
    checklist=["Nature des travaux (décoration, ravalement, revêtements…)", "Chantiers chez des particuliers et professionnels", "Matériel et véhicule", "Chiffre d’affaires et sinistralité"],
    faq=[("Le peintre a-t-il besoin d’une décennale ?", "Cela dépend des travaux : les travaux de bâtiment relevant de la loi imposent la décennale. La peinture décorative seule relève souvent de la responsabilité civile professionnelle."),
         ("Les éclaboussures sont-elles couvertes ?", "Les dommages aux biens des clients pendant l’intervention peuvent être couverts par la responsabilité civile ou les biens confiés, selon le contrat.")],
    related=[("btp.html", "Bâtiment et travaux publics"), ("decennale.html", "Assurance décennale"), ("plombier.html", "Plombier-chauffagiste"), ("macon.html", "Maçon")],
)

# ---------------------------------------------------------------------------
# COMMERCES — métiers / secteur P2
# ---------------------------------------------------------------------------
P2["boulangerie.html"] = page(
    file="boulangerie.html", crumbs=C_COMMERCES, title="Assurance boulangerie-pâtisserie : local, matériel, clients | ComparateurPro",
    desc="Assurances de la boulangerie-pâtisserie : local commercial, fours et matériel, perte d’exploitation, responsabilité produit et protection des salariés.",
    eyebrow="COMMERCES · MÉTIER", h1="Assurances de la boulangerie-pâtisserie",
    lead="Une boulangerie combine un point de vente, un laboratoire, des équipements coûteux et une production alimentaire. Un incendie de four, une panne de chambre froide ou une intoxication alimentaire peuvent arrêter l’activité.",
    hero_img="assets/commercant.webp",
    intro=("Un local de vente et un laboratoire sous le même toit", "Les risques incluent incendie (fours, extraction), dégât des eaux, panne de froid, vol, et responsabilité liée aux produits vendus. La perte d’exploitation est souvent le poste le plus important en cas d’arrêt."),
    sections=[("01", "Protections prioritaires", ["Multirisque professionnelle (local, matériel, marchandises)", "Perte d’exploitation", "Responsabilité civile exploitation et produit"], ["Incendie, extraction, fours", "Panne de chambre froide et perte de marchandises", "Vol et vandalisme", "Responsabilité vis-à-vis des clients"]),
              ("02", "Salariés et ventes", ["Mutuelle collective et prévoyance", "Ventes à crédit et impayés (assurance-crédit)", "Véhicule de livraison"], ["Effectif, apprentis et saisonniers", "Clients professionnels et impayés", "Tournées de livraison"])],
    checklist=["Surface du local et du laboratoire", "Valeur des équipements (fours, chambres froides)", "Chiffre d’affaires et part de la vente sur place", "Effectif et véhicule"],
    faq=[("La panne électrique qui gâte les stocks est-elle couverte ?", "La perte de marchandises par panne de froid peut être prévue par une garantie spécifique ou une extension. Vérifiez le contrat."),
         ("La responsabilité produit est-elle couverte ?", "Une responsabilité civile produit peut couvrir les dommages causés par les produits vendus. Vérifiez sa présence et ses plafonds.")],
    related=[("commerces.html", "Commerce de proximité"), ("local-commercial.html", "Assurance local commercial"), ("assurance-multirisque-professionnelle.html", "Multirisque professionnelle"), ("restaurant.html", "Restaurant")],
)

P2["commerce-alimentaire.html"] = page(
    file="commerce-alimentaire.html", crumbs=C_COMMERCES, title="Assurance commerce alimentaire : stocks, froid, responsabilité | ComparateurPro",
    desc="Assurances du commerce alimentaire : stocks et marchandises périssables, chaîne du froid, responsabilité produit, local commercial et perte d’exploitation.",
    eyebrow="COMMERCES · MÉTIER", h1="Assurances du commerce alimentaire",
    lead="Un commerce alimentaire dépend de stocks périssables et de la chaîne du froid. Une panne, un dégât des eaux ou un sinistre peut entraîner une perte de marchandises et une interruption d’activité immédiates.",
    hero_img="assets/commercant.webp",
    intro=("Le périssable et l’hygiène au centre des risques", "En plus des risques classiques du commerce (incendie, vol, dégât des eaux), les marchandises périssables et la sécurité alimentaire imposent des garanties adaptées : perte de stocks, frais de retrait ou de destruction, responsabilité produit."),
    sections=[("01", "Protections prioritaires", ["Multirisque professionnelle et perte de marchandises", "Garantie des marchandises périssables et panne de froid", "Responsabilité civile exploitation et produit"], ["Stocks périssables et valeurs maximales", "Chaîne du froid et dispositifs de secours", "Fermeture administrative ou retrait de produits"]),
              ("02", "Conformité et salariés", ["Traçabilité et procédures de retrait", "Mutuelle et prévoyance des salariés", "Véhicules de livraison"], ["Procédures et obligations sanitaires", "Effectif et saisonniers", "Livraisons et véhicules"])],
    checklist=["Nature des produits (frais, congelés, secs)", "Valeur maximale des stocks", "Équipements de froid et alimentation de secours", "Effectif et véhicules"],
    faq=[("La perte de marchandises par panne de froid est-elle assurée ?", "Elle peut être couverte par une garantie spécifique, avec des conditions (maintien de la chaîne du froid, entretien du matériel, procédures de contrôle). Vérifiez le contrat."),
         ("Mon assurance couvre-t-elle un retrait de produits ?", "Les frais de retrait, de destruction ou de communication peuvent être couverts selon les garanties. Vérifiez les plafonds et les conditions.")],
    related=[("commerces.html", "Commerce de proximité"), ("boulangerie.html", "Boulangerie-pâtisserie"), ("local-commercial.html", "Assurance local commercial"), ("assurance-credit.html", "Assurance-crédit")],
)

P2["commerce-de-gros.html"] = page(
    file="commerce-de-gros.html", crumbs=[("index.html", "Accueil"), ("assurance-professionnels.html", "Votre métier")],
    title="Assurance commerce de gros et distribution B2B | ComparateurPro",
    desc="Assurances du commerce de gros et de la distribution B2B : entrepôts et stocks, transport, crédit client, responsabilité produit et véhicules.",
    eyebrow="VOTRE MÉTIER · COMMERCE DE GROS", h1="Assurances du commerce de gros et de la distribution B2B",
    lead="Stocks importants, entrepôts, transport de marchandises et clients professionnels payant à échéance : le négoce B2B cumule des risques matériels, logistiques et financiers qui nécessitent des garanties coordonnées.",
    hero_img="assets/business.webp",
    intro=("Des valeurs élevées en stock et des encours clients", "Le commerce de gros combine des stocks concentrés, des flux de transport et des délais de paiement. Les risques à couvrir incluent l’incendie et le vol des stocks, les avaries de transport et les impayés clients."),
    sections=[("01", "Protections prioritaires", ["Multirisque professionnelle et entrepôt (stocks, bâtiments, matériel)", "Assurance des marchandises transportées", "Assurance-crédit pour les encours clients"], ["Valeurs maximales en stock", "Transport et entreposage", "Encours et délais de paiement"]),
              ("02", "Responsabilités et véhicules", ["Responsabilité civile exploitation et produit", "Véhicules et flotte de livraison", "Protection des salariés"], ["Responsabilité produit", "Flotte et conducteurs", "Mutuelle et prévoyance collective"])],
    checklist=["Valeurs des stocks et des bâtiments", "Transporteurs et conditions de livraison", "Encours clients et durée des crédits", "Effectif et flotte"],
    faq=[("Faut-il une assurance-crédit en commerce de gros ?", "Dès que les encours clients sont importants, l’assurance-crédit peut couvrir une partie du risque d’impayé. Elle implique de respecter les règles de gestion de vos créances."),
         ("Les marchandises en transit sont-elles couvertes ?", "L’assurance du véhicule ne couvre pas les marchandises : une garantie transport dédiée est nécessaire.")],
    related=[("entrepot.html", "Assurance entrepôt"), ("marchandises-transportees.html", "Marchandises transportées"), ("assurance-credit.html", "Assurance-crédit"), ("transport-logistique.html", "Transport et logistique")],
)

P2["restaurant.html"] = page(
    file="restaurant.html", crumbs=C_HOTEL, title="Assurance restaurant : cuisine, clients, salariés | ComparateurPro",
    desc="Assurances du restaurant : incendie de cuisine, dégâts des eaux, responsabilité clients, perte d’exploitation, salariés et véhicules.",
    eyebrow="HÔTELLERIE-RESTAURATION · MÉTIER", h1="Assurances du restaurant",
    lead="Une cuisine, une salle, des clients, des stocks alimentaires et du personnel : le restaurant concentre des risques fréquents et une grande sensibilité à l’arrêt d’activité. Une multirisque adaptée et une responsabilité civile solide sont essentielles.",
    hero_img="assets/services.webp",
    intro=("Les risques les plus fréquents en restauration", "Feu de cuisine et extraction, dégât des eaux, chute d’un client, intoxication alimentaire, vol de matériel et fermeture administrative : tous ont un impact direct sur le chiffre d’affaires."),
    sections=[("01", "Protections prioritaires", ["Multirisque professionnelle et perte d’exploitation", "Responsabilité civile exploitation et produit", "Assurance des salariés (mutuelle, prévoyance)"], ["Incendie et extraction de cuisine", "Responsabilité vis-à-vis des clients", "Intoxication alimentaire et retrait de produits"]),
              ("02", "Selon l’activité", ["Terrasse et mobilier extérieur", "Livraison et véhicules", "Événements et traiteur"], ["Mobilier extérieur et vent", "Véhicules de livraison", "Activités événementielles"])],
    checklist=["Type de restauration (traditionnelle, rapide, traiteur)", "Surface salle et cuisine, extraction", "Chiffre d’affaires et nombre de couverts", "Effectif et convention collective"],
    faq=[("L’incendie de hotte est-il couvert ?", "L’incendie est généralement couvert par la multirisque ; les conditions peuvent imposer un entretien de l’extraction. Vérifiez les obligations de prévention."),
         ("La fermeture administrative est-elle couverte ?", "Elle peut être prévue par une extension de perte d’exploitation. Vérifiez les conditions et limites.")],
    related=[("hotellerie-restauration.html", "Hôtellerie et restauration"), ("hotel.html", "Hôtel"), ("local-commercial.html", "Assurance local commercial"), ("assurance-salaries.html", "Protection des salariés")],
)

P2["hotel.html"] = page(
    file="hotel.html", crumbs=C_HOTEL, title="Assurance hôtel : bâtiment, clients, dépôt, salariés | ComparateurPro",
    desc="Assurances de l’hôtel : bâtiment et mobilier, responsabilité vis-à-vis des clients, objets confiés, perte d’exploitation, salariés et véhicules.",
    eyebrow="HÔTELLERIE-RESTAURATION · MÉTIER", h1="Assurances de l’hôtel",
    lead="Un hôtel combine des chambres, des espaces communs, parfois une restauration, et des clients qui confient leurs affaires. Les risques touchent les personnes, les biens et l’image de l’établissement.",
    hero_img="assets/services.webp",
    intro=("Responsabilité liée à l’hébergement", "L’hôtelier est responsable des effets personnels déposés dans les chambres selon les limites prévues par les textes, et peut être mis en cause pour un dommage subi par un client dans l’établissement. Les garanties spécifiques complètent la multirisque."),
    sections=[("01", "Protections prioritaires", ["Multirisque professionnelle (bâtiment, mobilier, perte d’exploitation)", "Responsabilité civile exploitation et objets confiés", "Assurance des salariés"], ["Incendie, dégât des eaux, vol", "Responsabilité client et objets déposés", "Fermeture et perte d’exploitation"]),
              ("02", "Équipements et services", ["Piscine, spa, salle de sport et restauration", "Véhicules de navette ou de service", "Sécurité des données clients"], ["Installations de loisirs et obligations spécifiques", "Véhicules et navettes", "Cyber risques (données clients)"])],
    checklist=["Nombre de chambres et d’espaces communs", "Activités annexes (restaurant, spa, piscine)", "Chiffre d’affaires et saisonnalité", "Effectif et sous-traitants"],
    faq=[("Que couvre l’assurance des objets confiés ?", "Les effets personnels des clients peuvent être couverts dans les limites prévues par le contrat et les textes applicables. Vérifiez les plafonds et exclusions."),
         ("Faut-il une assurance spécifique pour la piscine ou le spa ?", "Les installations de loisirs peuvent nécessiter des garanties particulières et le respect d’obligations réglementaires. Déclarez-les à votre assureur.")],
    related=[("hotellerie-restauration.html", "Hôtellerie et restauration"), ("restaurant.html", "Restaurant"), ("cyber-risques-professionnels.html", "Cyber risques"), ("assurance-salaries.html", "Protection des salariés")],
)

P2["coiffure-esthetique.html"] = page(
    file="coiffure-esthetique.html", crumbs=[("index.html", "Accueil"), ("assurance-professionnels.html", "Votre métier")],
    title="Assurance coiffure et esthétique : responsabilité et local | ComparateurPro",
    desc="Assurances du salon de coiffure et d’esthétique : local, matériel, responsabilité vis-à-vis des clients, produits, perte d’exploitation et prévoyance.",
    eyebrow="VOTRE MÉTIER · COIFFURE ET ESTHÉTIQUE", h1="Assurances du salon de coiffure et d’esthétique",
    lead="Un salon accueille du public, utilise des produits et des appareils techniques, et intervient directement sur les personnes. La responsabilité vis-à-vis des clients et la protection du local sont centrales.",
    hero_img="assets/commercant.webp",
    intro=("Intervention sur les personnes et produits utilisés", "Une réaction allergique, une brûlure, un dommage capillaire ou un litige sur une prestation peuvent engager la responsabilité du salon. Les appareils (fours, lampes UV) et les produits imposent aussi des obligations de sécurité."),
    sections=[("01", "Protections prioritaires", ["Responsabilité civile exploitation et professionnelle", "Multirisque professionnelle (local, matériel, perte d’exploitation)", "Responsabilité produit pour les produits vendus ou utilisés"], ["Étendue des prestations (coiffure, soins, onglerie, épilation…)", "Appareils techniques et conformité", "Produits utilisés et information des clients"]),
              ("02", "Local et équipe", ["Local commercial et bris de glace", "Salariés, apprentis et prévoyance collective", "Ventes de produits et litiges"], ["Statut du local et bail", "Mutuelle collective et prévoyance", "Ventes et responsabilité produit"])],
    checklist=["Prestations réalisées et techniques utilisées", "Appareils et conformité", "Effectif et apprentis", "Type de local et valeurs du matériel"],
    faq=[("Les dommages causés à un client par un traitement sont-ils couverts ?", "La responsabilité civile professionnelle ou exploitation peut couvrir les dommages corporels ou matériels causés aux clients, selon les garanties et exclusions (par exemple tests d’allergie non réalisés)."),
         ("Faut-il une assurance pour les appareils techniques ?", "La multirisque professionnelle peut couvrir les dommages au matériel et l’incendie lié aux appareils. Vérifiez les garanties et obligations d’entretien.")],
    related=[("commerces.html", "Commerce de proximité"), ("local-commercial.html", "Assurance local commercial"), ("responsabilite-civile-professionnelle.html", "Responsabilité civile professionnelle"), ("assurance-salaries.html", "Protection des salariés")],
)

# ---------------------------------------------------------------------------
# SERVICES — métiers P2
# ---------------------------------------------------------------------------
P2["freelance-informatique.html"] = page(
    file="freelance-informatique.html", crumbs=C_SERVICES,
    title="Assurance freelance informatique : RC pro, cyber, revenus | ComparateurPro",
    desc="Assurances du freelance informatique : responsabilité civile professionnelle, cyber risques, perte de données, protection de la santé et des revenus.",
    eyebrow="SERVICES · MÉTIER", h1="Assurances du freelance informatique",
    lead="Développement, debug, maintenance, conseil technique : une erreur ou une indisponibilité peut coûter cher à un client. La responsabilité civile professionnelle et la cyberassurance sont les protections clés du freelance informatique.",
    hero_img="assets/startup.webp",
    intro=("Code, données et disponibilité : trois sources de risque", "Un bug critique, une perte de données, une intrusion ou un retard de livraison peuvent être reprochés au prestataire. Les clients imposent souvent une RC professionnelle avec un plafond minimum et une clause de confidentialité."),
    sections=[("01", "Protections prioritaires", ["Responsabilité civile professionnelle (erreurs, omissions, retards)", "Cyber risques (violation de données, rançongiciel, indisponibilité)", "Complémentaire santé et prévoyance"], ["Clauses des contrats clients (plafonds, assurance exigée)", "Données manipulées et accès aux systèmes clients", "Sous-traitance éventuelle"]),
              ("02", "Points de vigilance", ["Exclusions courantes : fautes intentionnelles, manque à gagner non couvert", "Conserver les preuves d’intervention et de livraison", "Sauvegardes et sécurité des accès"], ["Définir la répartition des responsabilités avec le client", "Prévoir une clause de limitation de responsabilité", "Journaliser les interventions"])],
    checklist=["Prestations et technologies utilisées", "Contrats clients et exigences d’assurance", "Données et systèmes manipulés", "Statut et revenus à protéger"],
    faq=[("Un freelance informatique doit-il une RC pro ?", "Elle n’est pas toujours imposée par la loi, mais elle est souvent exigée par les clients et couvre les dommages immatériels liés à la prestation. C’est une protection fortement recommandée."),
         ("Cyberassurance et RC pro sont-elles redondantes ?", "Non : la RC pro couvre les dommages causés au client par la prestation ; la cyberassurance couvre les incidents de sécurité (violation de données, rançongiciel) et leurs conséquences.")],
    related=[("services-conseil.html", "Services, conseil et numérique"), ("consultant.html", "Consultant / société de conseil"), ("cyber-risques-professionnels.html", "Cyber risques"), ("micro-entrepreneurs.html", "Micro-entrepreneurs et freelances")],
)

P2["agence-communication.html"] = page(
    file="agence-communication.html", crumbs=C_SERVICES,
    title="Assurance agence de communication : RC pro et cyber | ComparateurPro",
    desc="Assurances d’une agence de communication : responsabilité civile professionnelle, droits d’auteur, cyber risques, production et salariés.",
    eyebrow="SERVICES · MÉTIER", h1="Assurances de l’agence de communication",
    lead="Création, publicité, événementiel, digital : une agence expose son client par ses conseils, ses créations et ses campagnes. La responsabilité civile professionnelle, la protection des droits et la cyberassurance sont à examiner.",
    hero_img="assets/startup.webp",
    intro=("Des risques de conseil, de création et de données", "Une campagne contestée, un contenu litigieux, une erreur de ciblage, une fuite de données ou un dommage à l’image du client peuvent engager la responsabilité de l’agence. Les contrats clients encadrent souvent les responsabilités."),
    sections=[("01", "Protections prioritaires", ["Responsabilité civile professionnelle (conseil, création, erreur)", "Cyber risques et protection des données", "Assurance des salariés et des locaux"], ["Reprise de responsabilité dans les contrats clients", "Cessions de droits et contenus tiers", "Données clients et campagnes"]),
              ("02", "Points de vigilance", ["Vérifier les cessions de droits et les autorisations d’utilisation d’images", "Sous-traitants créatifs et freelances", "Plafonds adaptés aux campagnes"], ["Clauses de responsabilité et plafonds", "Assurance des prestataires et freelances", "Gestion des données et accès"])],
    checklist=["Types de prestations (création, média, événementiel, digital)", "Contrats clients et clauses de responsabilité", "Sous-traitants et freelances", "Données et comptes gérés pour les clients"],
    faq=[("Les contenus créés peuvent-ils engager l’agence ?", "Oui : contrefaçon, droit à l’image ou contenu trompeur peuvent engager la responsabilité de l’agence. Des vérifications et des clauses contractuelles sont essentielles."),
         ("Faut-il une cyberassurance pour une agence ?", "Dès que l’agence gère des comptes, des données ou des sites clients, une cyberassurance complète la RC professionnelle.")],
    related=[("services-conseil.html", "Services, conseil et numérique"), ("consultant.html", "Consultant / société de conseil"), ("cyber-risques-professionnels.html", "Cyber risques"), ("responsabilite-civile-professionnelle.html", "Responsabilité civile professionnelle")],
)

# ---------------------------------------------------------------------------
# IMMOBILIER, TRANSPORT, AUTRES SECTEURS P2
# ---------------------------------------------------------------------------
P2["immobilier.html"] = page(
    file="immobilier.html", crumbs=[("index.html", "Accueil"), ("assurance-professionnels.html", "Votre métier")],
    title="Assurance immobilier : agences, gestion, syndics | ComparateurPro",
    desc="Assurances des professionnels de l’immobilier : responsabilité civile professionnelle, garanties financières, locaux, biens gérés et salariés.",
    eyebrow="VOTRE MÉTIER · IMMOBILIER", h1="Assurances des professionnels de l’immobilier",
    lead="Agents immobiliers, gestionnaires, syndics, marchands de biens : les métiers de l’immobilier manipulent des fonds, des mandats et des biens. Les obligations réglementaires et les garanties financières s’ajoutent à la responsabilité civile professionnelle.",
    hero_img="assets/droit.webp",
    intro=("Un secteur réglementé, des garanties financières", "Certaines activités immobilières sont soumises à des obligations d’assurance et de garantie financière (par exemple la gestion de fonds pour le compte de tiers). Vérifiez votre réglementation professionnelle et les garanties exigées."),
    sections=[("01", "Protections et obligations", ["Responsabilité civile professionnelle", "Garanties financières et assurance de responsabilité civile selon l’activité", "Multirisque des locaux et des biens gérés"], ["Carte professionnelle et obligations réglementaires", "Manipulation de fonds pour compte de tiers", "Biens et clés confiés"]),
              ("02", "Points de vigilance", ["Déclarer précisément les activités exercées", "Vérifier les plafonds exigés par la réglementation", "Documenter les mandats et opérations"], ["Activités réellement exercées", "Encours et fonds détenus", "Sinopage et réclamations"])],
    checklist=["Activités exercées et carte professionnelle", "Garanties financières et assurances en place", "Locaux et biens gérés", "Effectif et collaborateurs"],
    faq=[("Quelles assurances sont obligatoires en immobilier ?", "Cela dépend des activités (transaction, gestion locative, syndic, marchand de biens) : certaines imposent une responsabilité civile professionnelle et une garantie financière. Vérifiez votre réglementation."),
         ("Le syndic doit-il une assurance spécifique ?", "Le syndic professionnel est soumis à des obligations d’assurance et de garantie ; vérifiez les textes applicables et votre contrat.")],
    related=[("syndics-gestionnaires.html", "Syndics et gestionnaires"), ("responsabilite-civile-professionnelle.html", "Responsabilité civile professionnelle"), ("assurances-obligatoires.html", "Assurances obligatoires"), ("locaux-biens-professionnels.html", "Locaux et biens professionnels")],
)

P2["syndics-gestionnaires.html"] = page(
    file="syndics-gestionnaires.html", crumbs=[("index.html", "Accueil"), ("assurance-professionnels.html", "Votre métier"), ("immobilier.html", "Immobilier")],
    title="Assurance syndics et gestionnaires immobiliers | ComparateurPro",
    desc="Assurances des syndics et gestionnaires immobiliers : responsabilité civile professionnelle, garanties financières, gestion locative et copropriété.",
    eyebrow="IMMOBILIER · MÉTIER", h1="Assurances des syndics et gestionnaires immobiliers",
    lead="Un syndic ou gestionnaire immobilier gère des immeubles, des budgets, des fonds et des sinistres pour le compte de tiers. Sa responsabilité peut être engagée pour des erreurs de gestion ou des manquements, en plus des obligations réglementaires propres à l’activité.",
    hero_img="assets/droit.webp",
    intro=("Gestion pour compte de tiers et responsabilités multiples", "Les missions couvrent la gestion administrative et comptable, l’entretien, les travaux et les sinistres. La manipulation de fonds et la représentation des copropriétaires ou propriétaires imposent des garanties spécifiques."),
    sections=[("01", "Protections et obligations", ["Responsabilité civile professionnelle et garantie financière selon l’activité", "Multirisque des locaux et du matériel", "Protection des salariés"], ["Obligations réglementaires du syndic professionnel", "Gestion des fonds de copropriété ou de propriétaires", "Suivi des sinistres et des travaux"]),
              ("02", "Points de vigilance", ["Documenter les décisions et les appels de fonds", "Vérifier les attestations d’assurance des immeubles gérés", "Déclarer les activités et les mandats"], ["Procédures internes et contrôles", "Assurances des immeubles et copropriétés", "Litiges et réclamations"])],
    checklist=["Activités et mandats exercés", "Fonds gérés et garanties financières", "Immeubles et copropriétés gérés", "Effectif et collaborateurs"],
    faq=[("Le syndic professionnel doit-il une assurance spécifique ?", "Oui, les obligations réglementaires prévoient généralement une assurance de responsabilité civile professionnelle et une garantie financière. Vérifiez votre situation précise."),
         ("Quelles garanties pour la gestion locative ?", "La responsabilité civile professionnelle couvre les erreurs de gestion ; la garantie des loyers impayés ou la gestion des sinistres relèvent de dispositifs distincts.")],
    related=[("immobilier.html", "Immobilier"), ("responsabilite-civile-professionnelle.html", "Responsabilité civile professionnelle"), ("assurances-obligatoires.html", "Assurances obligatoires"), ("protection-juridique.html", "Protection juridique")],
)

P2["transport-logistique.html"] = page(
    file="transport-logistique.html", crumbs=[("index.html", "Accueil"), ("assurance-professionnels.html", "Votre métier")],
    title="Assurance transport et logistique : flotte, marchandises, entrepôt | ComparateurPro",
    desc="Assurances du transport et de la logistique : flotte de véhicules, marchandises transportées, entrepôts, responsabilité du transporteur et salariés.",
    eyebrow="VOTRE MÉTIER · TRANSPORT ET LOGISTIQUE", h1="Assurances du transport et de la logistique",
    lead="Des véhicules, des marchandises confiées, des entrepôts et des délais : le transport et la logistique cumulent des risques matériels, de responsabilité et de continuité. Les garanties doivent couvrir à la fois la flotte, les biens transportés et les sites.",
    hero_img="assets/business.webp",
    intro=("Trois familles de risques à coordonner", "La flotte automobile (véhicules et conducteurs), les marchandises (transport, entreposage, responsabilité du transporteur) et les sites logistiques (bâtiments, stocks, manutention) nécessitent des contrats complémentaires."),
    sections=[("01", "Protections prioritaires", ["Assurance flotte automobile", "Assurance des marchandises transportées et responsabilité du transporteur", "Multirisque entrepôt et responsabilité d’exploitation"], ["Nature des marchandises et valeurs", "Flotte et conducteurs", "Sites et zones de stockage"]),
              ("02", "Obligations et points de vigilance", ["Licences et autorisations de transport", "Conditions générales de vente et plafonds de responsabilité", "Sous-traitance et commissionnaires"], ["Conformité réglementaire du transporteur", "Contrats clients et limites de responsabilité", "Sous-traitants et partenaires"])],
    checklist=["Flotte et usage des véhicules", "Nature et valeur des marchandises", "Sites d’entreposage", "Sous-traitants et contrats de transport"],
    faq=[("La responsabilité du transporteur est-elle illimitée ?", "Non : elle est encadrée par les textes et les conventions applicables, avec des plafonds souvent bas. Une assurance complémentaire est recommandée."),
         ("Faut-il une assurance pour les marchandises entreposées ?", "Oui, si vous stockez des marchandises : une multirisque entrepôt ou une garantie des biens confiés est nécessaire selon le cas.")],
    related=[("flotte-automobile.html", "Flotte automobile"), ("marchandises-transportees.html", "Marchandises transportées"), ("entrepot.html", "Assurance entrepôt"), ("taxi-vtc.html", "Taxi et VTC")],
)

P2["taxi-vtc.html"] = page(
    file="taxi-vtc.html", crumbs=[("index.html", "Accueil"), ("assurance-professionnels.html", "Votre métier"), ("transport-logistique.html", "Transport et logistique")],
    title="Assurance taxi et VTC : véhicule, passagers, activité | ComparateurPro",
    desc="Assurances du taxi et du VTC : responsabilité civile du véhicule, garanties passagers, activité professionnelle, véhicule de remplacement et protection du conducteur.",
    eyebrow="TRANSPORT · MÉTIER", h1="Assurances du taxi et du VTC",
    lead="Un taxi ou un VTC transporte des passagers à titre onéreux : l’assurance du véhicule doit couvrir l’activité professionnelle, et les garanties complémentaires protègent le véhicule, les passagers et le conducteur.",
    hero_img="assets/business.webp",
    intro=("Une activité professionnelle qui doit être déclarée", "L’usage professionnel de transport de personnes n’est pas couvert par une assurance auto personnelle. L’assureur doit connaître l’activité exercée, le nombre de conducteurs et le mode d’exploitation (propriétaire, location, plateforme)."),
    sections=[("01", "Protections prioritaires", ["Responsabilité civile du véhicule pour l’activité de transport", "Garanties dommages au véhicule, vol, bris de glace", "Assistance et véhicule de remplacement"], ["Activité déclarée et conducteurs autorisés", "Conditions d’exploitation (plateforme, artisan)", "Garanties passagers et bagages"]),
              ("02", "Protéger le conducteur", ["Prévoyance et complémentaire santé", "Responsabilité civile professionnelle si activité de conseil ou d’organisation", "Obligations réglementaires (carte professionnelle, formation)"], ["Statut et protection sociale", "Accidents et arrêts de travail", "Conformité de l’activité"])],
    checklist=["Véhicule et valeur", "Activité exacte (taxi, VTC, occasionnel)", "Conducteurs et rythme d’activité", "Statut et revenus"],
    faq=[("Mon assurance auto personnelle couvre-t-elle mon activité VTC ?", "Non, en général : l’activité professionnelle de transport de personnes doit être déclarée. Sans déclaration, le sinistre peut ne pas être couvert."),
         ("Le véhicule de remplacement est-il prévu ?", "C’est une option fréquente et souvent utile pour un professionnel dont le véhicule est immobilisé. Vérifiez les conditions.")],
    related=[("transport-logistique.html", "Transport et logistique"), ("auto-utilitaire.html", "Auto et utilitaire professionnel"), ("flotte-automobile.html", "Flotte automobile"), ("micro-entrepreneurs.html", "Micro-entrepreneurs et freelances")],
)

P2["garages-automobile.html"] = page(
    file="garages-automobile.html", crumbs=[("index.html", "Accueil"), ("assurance-professionnels.html", "Votre métier")],
    title="Assurance garage et professionnels de l’automobile | ComparateurPro",
    desc="Assurances des garages et professionnels de l’automobile : véhicules confiés, responsabilité, locaux, matériel, véhicules d’essai et salariés.",
    eyebrow="VOTRE MÉTIER · GARAGES ET AUTOMOBILE", h1="Assurances des garages et professionnels de l’automobile",
    lead="Un garage reçoit des véhicules confiés par des clients, réalise des réparations, parfois des essais et du stockage. Les risques portent sur les véhicules confiés, les locaux, le matériel et la responsabilité professionnelle.",
    hero_img="assets/business.webp",
    intro=("Des véhicules de clients stockés et manipulés", "Un véhicule endommagé pendant une réparation, un vol dans l’atelier, un incendie ou un essai routier peuvent engager la responsabilité du garage. Les garanties « véhicules confiés » et la responsabilité civile professionnelle sont centrales."),
    sections=[("01", "Protections prioritaires", ["Responsabilité civile professionnelle et exploitation", "Garantie des véhicules confiés (stationnement, essais, déplacement)", "Multirisque du local et du matériel"], ["Nombre et valeur des véhicules confiés", "Essais routiers et conducteurs", "Atelier, ponts, produits et sécurité"]),
              ("02", "Points de vigilance", ["Encadrer les essais routiers (conducteurs, assurance)", "Sécuriser le stationnement des véhicules clients", "Déclarer les véhicules de courtoisie et de démonstration"], ["Protocole de prise en charge des véhicules", "Conducteurs autorisés", "Véhicules de prêt ou de démonstration"])],
    checklist=["Local, atelier et stationnement", "Véhicules confiés et essais routiers", "Matériel et outillage", "Effectif et apprentis"],
    faq=[("Que couvre la garantie des véhicules confiés ?", "Elle couvre les dommages aux véhicules des clients pendant qu’ils sont sous la garde du garage (stationnement, réparation, essai), selon les conditions du contrat."),
         ("Les essais routiers sont-ils couverts ?", "À condition que les conducteurs et l’usage soient déclarés. Vérifiez les limites d’âge, de permis et les conditions d’assurance des véhicules concernés.")],
    related=[("commerces.html", "Commerce de proximité"), ("auto-utilitaire.html", "Auto et utilitaire professionnel"), ("local-commercial.html", "Assurance local commercial"), ("responsabilite-civile-professionnelle.html", "Responsabilité civile professionnelle")],
)

P2["e-commerce.html"] = page(
    file="e-commerce.html", crumbs=[("index.html", "Accueil"), ("assurance-professionnels.html", "Votre métier")],
    title="Assurance e-commerce : stocks, cyber, retours et litiges | ComparateurPro",
    desc="Assurances d’un site e-commerce : stocks et entrepôt, cyber risques, fraude, responsabilité produit, retours, transport et litiges.",
    eyebrow="VOTRE MÉTIER · E-COMMERCE", h1="Assurances de l’e-commerce",
    lead="Un site marchand dépend de son stock, de ses systèmes, de ses paiements et de la confiance de ses clients. Une attaque, une panne, une fraude ou un litige produit peut bloquer les ventes et engager la responsabilité du vendeur.",
    hero_img="assets/business.webp",
    intro=("Des risques numériques et matériels imbriqués", "Un site indisponible, une base de données piratée, une fraude au paiement, un stock dégradé ou un produit défectueux : l’e-commerce combine risques cyber, logistiques et de responsabilité. L’assurance doit couvrir l’ensemble du parcours, du stockage à la livraison."),
    sections=[("01", "Protections prioritaires", ["Cyber risques (indisponibilité, violation de données, fraude)", "Multirisque pour les stocks et l’entrepôt", "Responsabilité civile professionnelle et produit"], ["Hébergement et prestataires techniques", "Stock et entrepôt", "Données clients et paiements"]),
              ("02", "Transport, fraude et litiges", ["Marchandises transportées et litiges livraison", "Fraude au paiement et impayés", "Protection juridique pour les litiges clients"], ["Transporteurs et taux de litiges", "Moyens de paiement et fraude", "CGV et droit de rétractation"])],
    checklist=["Plateforme et prestataires techniques", "Valeurs des stocks et conditions d’entreposage", "Volume de commandes et pays de livraison", "Moyens de paiement et fraude constatée"],
    faq=[("Une panne du site est-elle couverte ?", "Les pertes liées à l’indisponibilité d’un site peuvent relever d’une cyberassurance, avec des conditions (cause, durée, perte de chiffre d’affaires). Vérifiez le contrat."),
         ("Qui est responsable si un colis arrive endommagé ?", "Cela dépend des conditions de vente et du transport : le vendeur reste souvent responsable vis-à-vis du client. Une assurance transport et une protection juridique peuvent aider.")],
    related=[("cyber-risques-professionnels.html", "Cyber risques"), ("entrepot.html", "Assurance entrepôt"), ("marchandises-transportees.html", "Marchandises transportées"), ("protection-juridique.html", "Protection juridique")],
)

P2["nettoyage.html"] = page(
    file="nettoyage.html", crumbs=[("index.html", "Accueil"), ("assurance-professionnels.html", "Votre métier")],
    title="Assurance entreprise de nettoyage : responsabilité et salariés | ComparateurPro",
    desc="Assurances des entreprises de nettoyage : responsabilité civile exploitation et professionnelle, biens confiés, salariés, véhicules et déplacements.",
    eyebrow="VOTRE MÉTIER · NETTOYAGE", h1="Assurances des entreprises de nettoyage",
    lead="Le nettoyage s’exerce souvent chez le client, avec des produits et du matériel, et parfois sur des biens sensibles. Les dommages causés aux locaux ou aux objets, les accidents et les déplacements constituent l’essentiel des risques.",
    hero_img="assets/services.webp",
    intro=("Un métier réalisé chez le client", "L’entreprise intervient sur des sites qu’elle ne maîtrise pas : bureaux, commerces, copropriétés, sites industriels. La responsabilité civile exploitation et professionnelle couvre les dommages causés aux biens et aux tiers pendant les prestations."),
    sections=[("01", "Protections prioritaires", ["Responsabilité civile exploitation et professionnelle", "Garantie des biens confiés ou des clés", "Multirisque du local (si dépôt) et du matériel"], ["Produits utilisés et compatibilité des surfaces", "Travail en hauteur et matériel", "Véhicules de service et déplacements"]),
              ("02", "Salariés et organisation", ["Prévoyance collective et accidents du travail", "Travail isolé et horaires décalés", "Sous-traitance et intérim"], ["Effectif et rotation du personnel", "Équipements de protection", "Responsabilité des sous-traitants"])],
    checklist=["Types de sites et prestations (bureaux, industrie, vitrerie…)", "Effectif et sous-traitants", "Matériel, produits et véhicules", "Biens ou clés confiés par les clients"],
    faq=[("Un dommage causé chez un client est-il couvert ?", "La responsabilité civile exploitation ou professionnelle peut couvrir les dommages causés aux biens du client pendant l’intervention, selon les garanties et exclusions."),
         ("Les salariés sont-ils couverts en cas d’accident ?", "Les accidents du travail relèvent du régime obligatoire ; une prévoyance collective peut compléter les indemnités. Vérifiez votre contrat collectif.")],
    related=[("services-conseil.html", "Services, conseil et numérique"), ("responsabilite-civile-professionnelle.html", "Responsabilité civile professionnelle"), ("assurance-salaries.html", "Protection des salariés"), ("assurance-multirisque-professionnelle.html", "Multirisque professionnelle")],
)

P2["securite.html"] = page(
    file="securite.html", crumbs=[("index.html", "Accueil"), ("assurance-professionnels.html", "Votre métier")],
    title="Assurance entreprise de sécurité : responsabilité et armes | ComparateurPro",
    desc="Assurances des entreprises de sécurité privée : responsabilité civile professionnelle, gardiennage, interventions, salariés et obligations réglementaires.",
    eyebrow="VOTRE MÉTIER · SÉCURITÉ PRIVÉE", h1="Assurances des entreprises de sécurité privée",
    lead="Une entreprise de sécurité privée engage sa responsabilité lors de missions de gardiennage, de surveillance ou d’intervention. Les obligations réglementaires (autorisation, formation) et les garanties de responsabilité civile professionnelle sont indissociables.",
    hero_img="assets/services.webp",
    intro=("Des missions sensibles, une réglementation stricte", "L’activité de sécurité privée est encadrée : autorisation d’exercice, formation des agents, déclaration des activités. La responsabilité civile professionnelle couvre les dommages causés dans le cadre des missions, selon les limites du contrat."),
    sections=[("01", "Protections prioritaires", ["Responsabilité civile professionnelle et exploitation", "Garanties spécifiques selon les missions (gardiennage, télésurveillance, intervention)", "Multirisque du local et du matériel"], ["Âge et qualification des agents", "Armement éventuel et conditions réglementaires", "Véhicules d’intervention"]),
              ("02", "Salariés et conformité", ["Prévoyance collective et accidents du travail", "Formation et encadrement", "Sous-traitance et intérim"], ["Autorisation d’exercice et déclarations", "Contrats clients et niveaux de service", "Incidents et déclarations"])],
    checklist=["Types de missions et sites", "Effectif, formation et autorisations", "Véhicules et matériel", "Contrats clients et exigences d’assurance"],
    faq=[("L’activité de sécurité privée est-elle réglementée ?", "Oui : autorisation d’exercice, formation et conditions d’aptitude sont prévues par les textes. Vérifiez votre conformité avec votre autorité de tutelle."),
         ("Les interventions des agents sont-elles couvertes ?", "Les dommages causés dans le cadre des missions peuvent être couverts par la responsabilité civile professionnelle, dans les limites du contrat et sous réserve du respect des règles d’intervention.")],
    related=[("services-conseil.html", "Services, conseil et numérique"), ("responsabilite-civile-professionnelle.html", "Responsabilité civile professionnelle"), ("assurance-salaries.html", "Protection des salariés"), ("assurances-obligatoires.html", "Assurances obligatoires")],
)

P2["formation.html"] = page(
    file="formation.html", crumbs=[("index.html", "Accueil"), ("assurance-professionnels.html", "Votre métier")],
    title="Assurance organisme de formation : locaux, apprenants, responsabilité | ComparateurPro",
    desc="Assurances d’un organisme de formation : locaux et salles, responsabilité vis-à-vis des apprenants, accidents, matériel, cyber et salariés.",
    eyebrow="VOTRE MÉTIER · FORMATION", h1="Assurances des organismes de formation",
    lead="Un organisme de formation accueille des apprenants dans ses locaux ou chez ses clients, utilise du matériel et engage sa responsabilité pédagogique. L’accueil du public et les lieux d’intervention sont les premiers points de vigilance.",
    hero_img="assets/services.webp",
    intro=("Accueil d’apprenants et responsabilité pédagogique", "Chute d’un stagiaire, dommage au matériel, contenu inadapté ou manquement à une obligation d’information peuvent engager la responsabilité de l’organisme. Les formations en entreprise ou sur site ajoutent des lieux d’intervention à déclarer."),
    sections=[("01", "Protections prioritaires", ["Responsabilité civile exploitation et professionnelle", "Multirisque du local, du matériel et des salles", "Cyber risques si formation à distance ou données d’apprenants"], ["Accueil du public et des apprenants", "Lieux d’intervention (sites clients, extérieur)", "Matériel pédagogique et informatique"]),
              ("02", "Qualité et obligations", ["Déclaration d’activité et référentiels qualité (selon les dispositifs)", "Sous-traitants formateurs", "Protection des données des apprenants"], ["Obligations réglementaires et qualité", "Formateurs indépendants et conventions", "Données et systèmes"])],
    checklist=["Types de formations et publics", "Locaux et lieux d’intervention", "Formateurs et sous-traitants", "Matériel et espaces numériques"],
    faq=[("Un accident d’apprenant pendant une formation est-il couvert ?", "La responsabilité civile exploitation peut couvrir les dommages causés aux apprenants, et l’organisme peut souscrire une assurance accidents corporels pour les stagiaires. Vérifiez les contrats."),
         ("Faut-il une assurance cyber pour la formation à distance ?", "Si vous traitez des données d’apprenants ou utilisez des plateformes en ligne, une cyberassurance peut couvrir les incidents et les pertes de données.")],
    related=[("services-conseil.html", "Services, conseil et numérique"), ("local-commercial.html", "Assurance local commercial"), ("cyber-risques-professionnels.html", "Cyber risques"), ("assurance-salaries.html", "Protection des salariés")],
)

# ---------------------------------------------------------------------------
# ENTREPRISES — P2
# ---------------------------------------------------------------------------
P2["eti-grandes-entreprises.html"] = page(
    file="eti-grandes-entreprises.html", crumbs=C_ENTREPRISE,
    title="Assurance ETI et grandes entreprises : programmes et risques | ComparateurPro",
    desc="Assurances des ETI et grandes entreprises : programmes d’assurance, sites multiples, risques industriels, responsabilités, cyber, flotte et hommes clés.",
    eyebrow="VOTRE ENTREPRISE · ETI ET GRANDES ENTREPRISES", h1="Assurances des ETI et grandes entreprises",
    lead="Une ETI ou une grande entreprise présente des risques diversifiés et interdépendants : plusieurs sites, des flottes, des engagements contractuels internationaux et des exigences de gouvernance. Les programmes d’assurance se construisent avec des courtiers et des assureurs spécialisés.",
    hero_img="assets/business.webp",
    intro=("Un programme d’assurance coordonné", "Les grands risques ne se limitent pas à une multirisque : ils combinent dommages aux biens et pertes d’exploitation, responsabilités (produit, environnement, dirigeants), transport, cyber, flotte, hommes clés et couvertures internationales."),
    sections=[("01", "Structure d’un programme", ["Programmes dommages et pertes d’exploitation multi-sites", "Responsabilités : produit, environnement, dirigeants, professionnelle", "Cyber, transport, flotte, hommes clés, couvertures internationales"], ["Cartographie des sites et des valeurs en risque", "Plafonds, franchises et programmes captifs éventuels", "Exigences contractuelles et réglementaires"]),
              ("02", "Gouvernance et prévention", ["Politique de prévention et de continuité", "Reporting des sinistres et suivi des actions", "Coordination des assureurs et courtiers"], ["Plan de prévention groupe", "Suivi des sinistres et indicateurs", "Conformité et audits"])],
    checklist=["Cartographie des sites et des activités", "Valeurs en risque et dépendances critiques", "Exigences contractuelles (clients, marchés, financements)", "Politique de prévention et de continuité"],
    faq=[("Une ETI peut-elle souscrire seule ses assurances ?", "Elle le peut, mais les grands risques nécessitent souvent l’accompagnement d’un courtier ou d’un assureur spécialisé pour structurer les garanties et coordonner les couvertures."),
         ("Faut-il une couverture internationale ?", "Dès que l’entreprise a des filiales, des salariés ou des biens à l’étranger, des programmes locaux et internationaux coordonnés sont généralement nécessaires.")],
    related=[("tpe-pme.html", "TPE et PME"), ("industrie.html", "Métier : industrie"), ("cyber-risques-professionnels.html", "Cyber risques"), ("assurance-multirisque-professionnelle.html", "Multirisque professionnelle")],
)

# ---------------------------------------------------------------------------
# BESOINS — P2
# ---------------------------------------------------------------------------
P2["assurance-apres-resiliation.html"] = page(
    file="assurance-apres-resiliation.html", crumbs=C_BESOINS,
    title="Assurance après résiliation : trouver un nouveau contrat | ComparateurPro",
    desc="Après une résiliation d’assurance professionnelle : préparer un nouveau dossier, déclarer la sinistralité, vérifier les délais de carence et les garanties.",
    eyebrow="VOTRE BESOIN · APRÈS UNE RÉSILIATION", h1="Assurance professionnelle après une résiliation",
    lead="Résiliation à l’initiative de l’assureur, non-renouvellement ou cessation de garantie : trouver un nouveau contrat demande de préparer un dossier transparent, en particulier sur la sinistralité, et de vérifier les délais de prise d’effet.",
    hero_img="assets/hero.webp",
    intro=("La transparence sur la sinistralité est déterminante", "Les assureurs demandent si un contrat a été résilié et les motifs de sinistres. Une déclaration complète et sincère permet d’obtenir des conditions justes ; l’omission peut entraîner la nullité ou la réduction d’indemnité en cas de sinistre."),
    sections=[("01", "Préparer un nouveau dossier", ["Historique des contrats et des sinistres", "Motifs de la résiliation ou du non-renouvellement", "Description à jour de l’activité et des valeurs"], ["Déclaration exacte de la sinistralité", "Justificatifs des mesures de prévention", "Attestations et états de sinistres"]),
              ("02", "Délais et continuité", ["Éviter toute période sans garantie", "Vérifier les délais de carence", "Demander confirmation écrite de la prise d’effet"], ["Date de fin des garanties actuelles", "Délai de carence du nouveau contrat", "Attestation de prise d’effet"])],
    checklist=["Contrat précédent et motifs de résiliation", "Relevé des sinistres", "Activité et valeurs actuelles", "Mesures de prévention en place"],
    faq=[("Un assureur peut-il refuser un dossier après résiliation ?", "Oui : chaque assureur apprécie librement le risque. Un dossier complet et des mesures de prévention peuvent améliorer les chances d’acceptation."),
         ("Dois-je déclarer la résiliation à mon nouvel assureur ?", "Oui : les contrats demandent généralement d’indiquer si un contrat a été résilié ou non renouvelé et d’en préciser les motifs.")],
    related=[("changer-assurance-professionnelle.html", "Changer d’assurance"), ("renouvellement-assurance-professionnelle.html", "Renouveler mon assurance"), ("devis.html", "Demander des devis"), ("besoins.html", "Votre besoin")],
)

P2["assurance-multi-etablissements.html"] = page(
    file="assurance-multi-etablissements.html", crumbs=C_BESOINS,
    title="Assurer plusieurs établissements : sites et multi-sites | ComparateurPro",
    desc="Assurer plusieurs établissements : déclaration des sites, plafonds, coordination des contrats, risques communs et organisation de la couverture multi-sites.",
    eyebrow="VOTRE BESOIN · MULTI-ÉTABLISSEMENTS", h1="Assurer plusieurs établissements",
    lead="Deux boutiques, un dépôt et un bureau, ou un réseau national : les sites multiples multiplient les risques et les valeurs à assurer. Une couverture bien organisée évite les lacunes, les doublons et les mauvaises surprises en cas de sinistre.",
    hero_img="assets/business.webp",
    intro=("Un enjeu de coordination", "Chaque site a ses spécificités (activité, surface, sécurité, valeurs) mais peut aussi dépendre des autres. L’objectif est d’avoir une vision d’ensemble claire, avec des plafonds adaptés et des franchises cohérentes."),
    sections=[("01", "Organiser la couverture multi-sites", ["Inventaire des sites, activités et valeurs par site", "Plafonds par site et plafond global", "Franchises et clauses de sinistre touchant plusieurs sites (catastrophes naturelles, événements climatiques)"], ["Cartographie et valeurs actualisées", "Dépendances entre sites (stockage unique, production unique)", "Programme dommages et perte d’exploitation"]),
              ("02", "Points de vigilance", ["Déclarer précisément les activités exercées sur chaque site", "Vérifier les limites par site et par sinistre", "Prévoir la coordination avec la flotte et le transport"], ["Description et adresses des sites", "Valeurs et mesures de prévention", "Coordination des contrats"])],
    checklist=["Liste des sites et surfaces", "Activités exercées par site", "Valeurs des biens et stocks", "Dépendances entre sites"],
    faq=[("Chaque site doit-il être mentionné au contrat ?", "Oui, en général : les contrats couvrent les établissements déclarés. Un site non déclaré peut ne pas être couvert."),
         ("Un plafond global suffit-il pour plusieurs sites ?", "Cela dépend des valeurs et de votre tolérance au risque. Vérifiez les limites par site et par sinistre, surtout en cas d’événement touchant plusieurs sites.")],
    related=[("locaux-biens-professionnels.html", "Locaux et biens professionnels"), ("assurance-multirisque-professionnelle.html", "Multirisque professionnelle"), ("entrepot.html", "Assurance entrepôt"), ("besoins.html", "Votre besoin")],
)

# ---------------------------------------------------------------------------
# CONSEILS — P2
# ---------------------------------------------------------------------------
P2["prevention-risques.html"] = page(
    file="prevention-risques.html", crumbs=C_CONSEILS,
    title="Prévention des risques professionnels : réduire sinistres et coûts | ComparateurPro",
    desc="Prévention des risques professionnels : sécurité incendie, dégâts des eaux, vol, cyber, dangers propres aux métiers et bonnes pratiques pour les entreprises.",
    eyebrow="CONSEILS · PRÉVENTION", h1="Prévention des risques professionnels : mieux vaut prévenir que déclarer",
    lead="La prévention réduit la fréquence et la gravité des sinistres — et influence souvent les conditions d’assurance. Quelques actions simples, adaptées à votre activité, font la différence.",
    hero_img="assets/business.webp",
    intro=("Une démarche utile à la fois pour la sécurité et pour l’assurance", "Les assureurs tiennent compte des mesures de prévention. Mais avant tout, la prévention protège les personnes, la continuité de l’activité et la réputation de l’entreprise."),
    sections=[("01", "Prévenir les risques matériels courants", ["Incendie : entretien des installations électriques, habilitation des intervenants, moyens de secours, permis de feu", "Dégâts des eaux : détection de fuite, maintenance des réseaux, consignes en cas de gel", "Vol : fermetures, alarme, éclairage, gestion des clés et des accès"], ["Rapports de vérification à jour", "Consignes affichées et exercices", "Registre des interventions et des contrôles"]),
              ("02", "Prévenir les risques numériques et humains", ["Sauvegardes déconnectées et testées, double authentification, gestion des accès, procédure en cas d’incident", "Évaluation des risques professionnels, formation, équipements de protection, organisation des secours"], ["Plan de continuité d’activité", "Sensibilisation des salariés", "Procédure de déclaration des sinistres"])],
    checklist=["Historique des sinistres et causes", "Installations et équipements critiques", "Mesures de sécurité existantes", "Procédures et formation du personnel"],
    faq=[("La prévention fait-elle baisser les cotisations ?", "Elle peut influencer les conditions et les franchises, mais aucun assureur ne garantit une remise automatique. Elle réduit surtout la fréquence et la gravité des sinistres."),
         ("Par où commencer ?", "Par un diagnostic simple : risques les plus fréquents et les plus coûteux, conformité des installations, procédures en cas de sinistre, sauvegardes et accès.")],
    related=[("assurance-multirisque-professionnelle.html", "Multirisque professionnelle"), ("cyber-risques-professionnels.html", "Cyber risques"), ("perte-exploitation.html", "Perte d’exploitation"), ("comparatifs.html", "Conseils et guides")],
)

P2["glossaire.html"] = page(
    file="glossaire.html", crumbs=C_CONSEILS,
    title="Glossaire de l’assurance professionnelle | ComparateurPro",
    desc="Glossaire des termes d’assurance professionnelle : plafond, franchise, exclusion, sinistre, prime, cotisation, RC pro, multirisque, perte d’exploitation.",
    eyebrow="CONSEILS · GLOSSAIRE", h1="Glossaire de l’assurance professionnelle",
    lead="Plafond, franchise, exclusion, sinistralité : les contrats d’assurance utilisent un vocabulaire précis. Ce glossaire explique les termes les plus courants pour vous aider à lire une proposition et à comparer des offres.",
    hero_img="assets/droit.webp",
    intro=("Lire un contrat avant de comparer", "Comprendre les termes vous aide à poser les bonnes questions et à repérer les points qui font la différence entre deux offres : plafonds, franchises, exclusions, conditions d’indemnisation."),
    sections=[("A — C", "Termes courants", ["Assuré : personne ou entreprise garantie par le contrat.", "Assureur : entreprise qui garantit les risques et indemnise les sinistres dans les conditions du contrat.", "Cotisation (ou prime) : somme versée par l’assuré en contrepartie de la garantie.", "Conditions générales / particulières : documents contractuels qui définissent les garanties, exclusions et obligations."], None),
              ("D — P", "Termes courants", ["Déclaration de sinistre : information donnée à l’assureur après un événement, dans les délais prévus.", "Exclusion : risque ou dommage non couvert par le contrat.", "Franchise : montant restant à la charge de l’assuré en cas de sinistre.", "Plafond (ou limite de garantie) : montant maximal indemnisable par sinistre ou par année.", "Prescription : délai au-delà duquel une action n’est plus recevable (délais fixés par les textes)."], None),
              ("R — Z", "Termes courants", ["RC professionnelle : garantie des dommages causés à des tiers par une erreur ou omission dans la prestation.", "Multirisque professionnelle : contrat regroupant plusieurs garanties (biens, responsabilité, perte d’exploitation).", "Perte d’exploitation : manque à gagner et frais supplémentaires consécutifs à un sinistre.", "Sinistralité : ensemble des sinistres survenus, leur fréquence et leur coût.", "Sous-assurance : situation où les valeurs déclarées sont inférieures aux valeurs réelles, avec réduction possible de l’indemnisation."], None)],
    faq=[("Un terme n’est pas dans le glossaire ?", "Demandez à l’assureur de l’expliquer par écrit. Les définitions contractuelles précises figurent dans les conditions générales."),
         ("Le glossaire remplace-t-il les conditions du contrat ?", "Non : il donne un repère. Seules les conditions du contrat font foi.")],
    related=[("faq.html", "FAQ assurance professionnelle"), ("rc-pro-ou-multirisque.html", "RC pro ou multirisque ?"), ("prix-assurance-pro.html", "Combien coûte une assurance pro ?"), ("comparatifs.html", "Conseils et guides")],
)

# ---------------------------------------------------------------------------
# ASSISTANCE — P2
# ---------------------------------------------------------------------------
P2["assistance.html"] = page(
    file="assistance.html", crumbs=[("index.html", "Accueil")],
    title="Aide et contact : assistance ComparateurPro | ComparateurPro",
    desc="Aide et contact de ComparateurPro : nous contacter, suivre une demande, déclarer un sinistre, obtenir des attestations et contrats.",
    eyebrow="AIDE ET CONTACT", h1="Aide et contact",
    lead="Besoin d’aide sur le site ou sur une demande ? Cette rubrique regroupe l’essentiel : nous contacter, suivre votre demande, savoir à qui déclarer un sinistre et où obtenir attestations et contrats.",
    hero_img="assets/services.webp", no_form=True, cta="Voir nos coordonnées", cta_href="nous-contacter.html",
    intro=("ComparateurPro vous aide sur le site ; votre assureur gère votre contrat", "ComparateurPro est un service de mise en relation : il ne gère ni les contrats, ni les cotisations, ni les sinistres. Pour ces sujets, adressez-vous à votre assureur."),
    cards_eyebrow="LES RÉPONSES RAPIDES", cards_title="Choisir votre demande", cards_intro="Chaque page précise l’interlocuteur et la démarche.",
    cards=[("nous-contacter.html", "01", "Nous contacter"), ("suivi-demande.html", "02", "Suivre ma demande"), ("qui-contacter-sinistre.html", "03", "À qui déclarer un sinistre ?"), ("attestations-contrats.html", "04", "Où obtenir mes attestations et contrats ?"), ("faq.html", "05", "Questions fréquentes"), ("reclamations.html", "06", "Réclamations et médiation")],
    faq=[("Puis-je déclarer un sinistre via ComparateurPro ?", "Non : une déclaration de sinistre doit être adressée à votre assureur, selon les coordonnées figurant sur votre contrat."),
         ("Comment savoir où en est ma demande de mise en relation ?", "Consultez la page « Suivre ma demande » et répondez au message de confirmation lorsque celui-ci est disponible.")],
    related=[("nous-contacter.html", "Nous contacter"), ("suivi-demande.html", "Suivre ma demande"), ("faq.html", "Questions fréquentes"), ("informations.html", "À propos et informations légales")],
)

P2["suivi-demande.html"] = page(
    file="suivi-demande.html", crumbs=C_ASSISTANCE,
    title="Suivre ma demande de mise en relation | ComparateurPro",
    desc="Suivre sa demande de mise en relation : délais, interlocuteurs, demandes d’informations complémentaires et recours en cas de difficulté.",
    eyebrow="AIDE ET CONTACT · SUIVI", h1="Suivre ma demande",
    lead="Après l’envoi de votre demande, les assureurs partenaires peuvent vous contacter pour préciser votre situation. Voici comment suivre l’avancement et que faire si vous n’avez pas de nouvelles.",
    hero_img="assets/services.webp", no_form=True, cta="Nous contacter", cta_href="nous-contacter.html",
    intro=("Une transmission confirmée, puis une étude par les partenaires", "Une demande n’est considérée comme transmise que lorsque le service destinataire a répondu par un succès vérifiable. Ensuite, chaque assureur étudie votre dossier selon son appétence et décide librement des suites."),
    sections=[("01", "Suivre l’avancement", ["Conservez l’identifiant ou le message de confirmation affiché lors de l’envoi (si disponible).", "Rappelez la date de votre demande et l’objet (activité, assurance concernée) lors de tout échange.", "Un nouveau besoin ou une modification de situation : signalez-le pour actualiser votre dossier."], ["Référence ou message de confirmation (à conserver)", "Coordonnées utilisées dans le formulaire", "Échéance ou date importante liée à votre demande"]),
              ("02", "Que faire en cas de difficulté ?", ["Si aucune nouvelle n’est parvenue après un délai raisonnable, vous pouvez refaire une demande actualisée ou contacter le service via la page Nous contacter.", "Pour un échange sur un contrat, un sinistre ou une offre, adressez-vous directement à l’assureur."],
               ["Conserver les échanges écrits", "Vérifier les courriers ou e-mails (spams inclus)", "Utiliser la page Réclamations et médiation en cas de désaccord"])],
    faq=[("Comment savoir si ma demande a bien été transmise ?", "Le site affiche une confirmation uniquement lorsque le service destinataire a répondu par un succès vérifiable. À défaut, un message d’échec vous invite à réessayer."),
         ("Combien de temps faut-il attendre une réponse ?", "Le délai dépend des partenaires disponibles et de leur appétence. Aucun délai n’est garanti.")],
    related=[("nous-contacter.html", "Nous contacter"), ("devis.html", "Demander des devis"), ("reclamations.html", "Réclamations et médiation"), ("assistance.html", "Aide et contact")],
)

P2["qui-contacter-sinistre.html"] = page(
    file="qui-contacter-sinistre.html", crumbs=C_ASSISTANCE,
    title="À qui déclarer un sinistre professionnel ? | ComparateurPro",
    desc="Déclarer un sinistre professionnel : contacter son assureur, respecter les délais, rassembler les justificatifs et préserver les preuves.",
    eyebrow="AIDE ET CONTACT · SINISTRE", h1="À qui déclarer un sinistre ?",
    lead="En cas de sinistre professionnel, c’est votre assureur qui doit être contacté, dans les délais prévus par votre contrat. ComparateurPro n’intervient pas dans la déclaration ou l’indemnisation des sinistres.",
    hero_img="assets/droit.webp", no_form=True, cta="Voir mes droits et recours", cta_href="reclamations.html",
    intro=("Votre assureur est votre seul interlocuteur pour un sinistre", "Incendie, dégât des eaux, vol, dommage causé à un tiers, accident : contactez l’assureur mentionné sur votre attestation ou vos conditions générales, et suivez la procédure indiquée."),
    sections=[("01", "Les bons réflexes", ["Déclarer le sinistre dans les délais prévus par votre contrat (souvent cinq jours ouvrés, à vérifier dans vos conditions).", "Décrire les faits avec précision, accompagnés de photos, factures et justificatifs.", "Déclarer un dépôt de plainte au plus vite en cas de vol.", "Limiter l’aggravation des dommages et conserver les preuves."], ["Numéro et coordonnées de l’assureur dans votre contrat", "Date et circonstances du sinistre", "Photos, factures, constats, témoignages", "Échanges écrits avec l’assureur"]),
              ("02", "En cas de dommage causé à un tiers", ["Prévenez votre assureur et, si nécessaire, les secours. Ne reconnaissez pas de responsabilité à la place de l’assureur.", "Transmettez les courriers reçus d’un tiers à votre assureur dans les meilleurs délais."],
               ["Préserver les lieux et les preuves", "Transmettre les courriers des tiers", "Ne pas signer de transaction sans avis"])],
    faq=[("Puis-je déclarer un sinistre à ComparateurPro ?", "Non. ComparateurPro est un service de mise en relation : seule votre compagnie d’assurance peut enregistrer et instruire un sinistre."),
         ("Quel délai pour déclarer un sinistre ?", "Les délais sont prévus dans les conditions générales de votre contrat ; ils varient selon le sinistre. Vérifiez-les et déclarez au plus vite.")],
    related=[("attestations-contrats.html", "Attestations et contrats"), ("assistance.html", "Aide et contact"), ("reclamations.html", "Réclamations et médiation"), ("faq.html", "Questions fréquentes")],
)

P2["attestations-contrats.html"] = page(
    file="attestations-contrats.html", crumbs=C_ASSISTANCE,
    title="Où obtenir mes attestations et contrats d’assurance ? | ComparateurPro",
    desc="Obtenir ses attestations et contrats d’assurance professionnelle : auprès de son assureur ou courtier, documents utiles pour les clients, bailleurs et appels d’offres.",
    eyebrow="AIDE ET CONTACT · DOCUMENTS", h1="Où obtenir mes attestations et contrats ?",
    lead="Votre attestation d’assurance et vos conditions générales sont délivrées par votre assureur ou votre courtier. ComparateurPro ne conserve pas ces documents : il met en relation avec des partenaires.",
    hero_img="assets/droit.webp", no_form=True, cta="Poser une question", cta_href="nous-contacter.html",
    intro=("Des documents à conserver à portée de main", "Bailleurs, clients, donneurs d’ordre et administrations demandent souvent une attestation d’assurance à jour. Anticipez ces demandes en conservant un dossier actualisé."),
    sections=[("01", "Où s’adresser", ["Demandez vos attestations à votre assureur ou à votre courtier, via l’espace client ou le contact indiqué sur votre contrat.", "Conservez vos conditions générales et particulières, et vérifiez les activités déclarées."], ["Échéance du contrat et dates de renouvellement", "Activités réellement déclarées", "Attestations demandées par vos clients ou bailleurs"]),
              ("02", "Bonnes pratiques", ["Conserver une copie des attestations dans un dossier partagé sécurisé.", "Vérifier la cohérence entre les activités déclarées et les chantiers ou prestations réalisés.", "Rappeler les échéances pour anticiper les renouvellements."],
               ["Contrôle annuel des attestations", "Mise à jour après un changement d’activité", "Transmission sécurisée aux clients"])],
    faq=[("ComparateurPro peut-il me fournir mon attestation ?", "Non : seuls votre assureur ou votre courtier délivrent les attestations de contrat."),
         ("Mon attestation est-elle valable pour tous mes clients ?", "Elle couvre les activités qui y sont déclarées : vérifiez qu’elle correspond aux prestations ou chantiers concernés.")],
    related=[("assistance.html", "Aide et contact"), ("assurances-obligatoires.html", "Assurances obligatoires"), ("nous-contacter.html", "Nous contacter"), ("faq.html", "Questions fréquentes")],
)

P2["accessibilite.html"] = page(
    file="accessibilite.html", crumbs=C_INFO,
    title="Accessibilité du site ComparateurPro | ComparateurPro",
    desc="Accessibilité numérique de ComparateurPro : engagements, mesures mises en œuvre, limitations connues et moyens de signaler un problème d’accessibilité.",
    eyebrow="INFORMATIONS LÉGALES · ACCESSIBILITÉ", h1="Accessibilité numérique",
    lead="ComparateurPro souhaite rendre son site accessible au plus grand nombre. Cette page présente les mesures mises en œuvre, les limites connues et la façon de signaler une difficulté.",
    hero_img="assets/droit.webp", no_form=True, cta="Signaler un problème", cta_href="nous-contacter.html",
    intro=("Une démarche continue", "L’accessibilité est un effort continu : nous intégrons progressivement des pratiques conformes aux recommandations du référentiel général d’amélioration de l’accessibilité (RGAA). Ce site n’a pas encore fait l’objet d’un audit complet."),
    sections=[("01", "Mesures mises en œuvre", ["Structure sémantique : titres hiérarchisés, liens descriptifs, navigation landmark et fil d’Ariane.", "Lien d’évitement vers le contenu principal sur chaque page.", "Focus clavier visible, contrastes vérifiés, libellés de formulaires associés, messages d’erreur explicites.", "Respect de la préférence de mouvement réduit pour les animations."], ["Navigation au clavier", "Compatibilité avec les lecteurs d’écran", "Redimensionnement du texte et zoom", "Formulaires avec labels et messages d’erreur"]),
              ("02", "Limitations connues et signalement", ["Certains contenus visuels peuvent ne pas disposer de descriptions détaillées ; les documents tiers (PDF) ne sont pas concernés.", "Les pages anciennes font l’objet d’améliorations progressives.", "Pour signaler un problème d’accessibilité : utilisez la page Nous contacter."],
               ["Signaler un contenu inaccessible", "Préciser la page et la difficulté rencontrée", "Réponse dans les meilleurs délais"])],
    faq=[("Le site a-t-il été audité par un tiers ?", "Pas encore : les mesures décrites sont mises en œuvre au fil de l’eau. Un audit externe pourra être envisagé."),
         ("Comment signaler une difficulté ?", "Via la page Nous contacter ou par le canal de contact qui sera précisé dans les mentions légales.")],
    related=[("informations.html", "À propos et informations légales"), ("nous-contacter.html", "Nous contacter"), ("mentions-legales.html", "Mentions légales"), ("confidentialite.html", "Politique de confidentialité")],
)
