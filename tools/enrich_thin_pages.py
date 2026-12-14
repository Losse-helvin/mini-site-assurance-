#!/usr/bin/env python3
"""Enrichit les 15 pages existantes « fines » (contenu minimal) sans changer leur URL.

Pour chaque page listée dans ENRICH, insère avant la section « POUR ALLER PLUS LOIN »
(section.topic-related) :
  - une grille de cartes « LES SOLUTIONS À EXAMINER » (page-solutions / jump-grid) ;
  - des sections détaillées (page-details / detail-section) ;
  - un bloc checklist (topic-detail) ;
  - une FAQ (page-faq).

Idempotent : si la page contient déjà le marqueur `data-enrichi="v1"`, elle est ignorée.
Les contenus restent généraux : aucune garantie, aucun tarif ni partenaire n'est affirmé.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import site_common

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site-assurances_02")
MARKER = 'data-enrichi="v1"'

ENRICH = {
    # ------------------------------------------------------------------ P1
    "responsabilite-civile-professionnelle.html": dict(
        cards_title="Situations à examiner selon votre activité",
        cards_intro="Chaque page ci-dessous précise un aspect distinct de la responsabilité professionnelle.",
        cards=[
            ("rc-exploitation.html", "01", "RC exploitation : dommages liés à l’activité"),
            ("rc-dirigeants.html", "02", "RC des dirigeants : responsabilité personnelle"),
            ("rc-medicale.html", "03", "RC médicale : professions de santé"),
            ("assurance-profession-liberale.html", "04", "Professions libérales et santé"),
            ("assurances-obligatoires.html", "05", "Assurances obligatoires selon le métier"),
            ("rc-pro-ou-multirisque.html", "06", "RC pro ou multirisque : que choisir ?"),
        ],
        sections=[
            ("01", "Ce que la RC professionnelle peut couvrir",
             ["Les dommages corporels, matériels et immatériels causés à un tiers du fait d’une erreur, d’une omission, d’un conseil ou d’une prestation font partie des risques généralement visés. Les conséquences d’un retard de livraison ou d’un défaut de conformité peuvent aussi être concernées lorsque le contrat le prévoit.",
              "Les limites tiennent aux plafonds, franchises et exclusions : fautes intentionnelles, manquement à une obligation réglementaire spécifique, dommages non déclarés, activités non mentionnées."],
             ["Définition contractuelle des dommages couverts", "Activités et prestations réellement déclarées", "Plafonds par sinistre et par année", "Franchises et exclusions"]),
            ("02", "Quand la RC professionnelle est exigée",
             ["Certaines professions réglementées (santé, droit, chiffre, courtage, immobilier, construction, transport…) ont une obligation d’assurance prévue par leurs textes. Pour les autres activités, la RC professionnelle est souvent demandée par les clients, les donneurs d’ordre et les appels d’offres.",
              "Vérifiez votre réglementation professionnelle et les clauses de vos contrats clients : elles peuvent imposer un plafond minimum, une attestation nominative ou une clause de renonciation à recours."],
             ["Obtenir l’attestation d’assurance à jour", "Vérifier les plafonds exigés par vos clients", "Déclarer les nouvelles activités et sous-traitants"]),
            ("03", "Préparer sa demande : les informations utiles",
             ["L’assureur apprécie le risque à partir de votre activité, de votre chiffre d’affaires, de vos clients, des dommages potentiels et de votre sinistralité. Un dossier précis permet d’éviter les déclarations inexactes, qui peuvent réduire l’indemnisation ou entraîner la nullité du contrat."],
             ["Répartition du chiffre d’affaires par activité", "Exemples de dommages redoutés et montants en jeu", "Sinistralité des cinq dernières années", "Suivi des mesures de prévention et de conformité"]),
        ],
        checklist=["Activités et prestations exactement décrites", "Clients et exigences d’assurance", "Montants des prestations et plafonds souhaités", "Sinistralité et résiliations antérieures"],
        faq=[
            ("Une RC professionnelle couvre-t-elle automatiquement toutes les prestations de l’entreprise ?", "Non : les garanties portent sur les activités déclarées au contrat. Toute nouvelle prestation ou technique doit être signalée à l’assureur."),
            ("Le client peut-il me demander une attestation ?", "Oui, c’est fréquent. L’attestation est délivrée par votre assureur ou courtier et mentionne les garanties et plafonds souscrits."),
            ("Que se passe-t-il en cas de déclaration inexacte ?", "L’omission ou l’inexactitude peut entraîner la réduction de l’indemnité ou la nullité du contrat selon les textes. Déclarez toutes les informations demandées."),
        ],
    ),
    "assurance-multirisque-professionnelle.html": dict(
        cards_title="Les garanties qui composent la multirisque",
        cards_intro="La multirisque regroupe plusieurs protections ; chaque page précise un type de risque.",
        cards=[
            ("locaux-biens-professionnels.html", "01", "Locaux et biens professionnels"),
            ("materiel-marchandises.html", "02", "Matériel et marchandises"),
            ("perte-exploitation.html", "03", "Perte d’exploitation"),
            ("local-commercial.html", "04", "Local commercial"),
            ("bureaux.html", "05", "Bureaux"),
            ("entrepot.html", "06", "Entrepôt"),
        ],
        sections=[
            ("01", "Les risques couramment regroupés",
             ["Un contrat multirisque professionnelle associe généralement des garanties de dommages aux biens (incendie, dégâts des eaux, vol, bris de glace), une responsabilité civile exploitation et, en option, la perte d’exploitation. Les extensions possibles concernent le matériel transporté, les biens confiés, les risques climatiques ou les équipements spécifiques.",
              "Toutes les garanties ne sont pas systématiques : le périmètre exact figure dans les conditions générales et particulières et dans les options souscrites."],
             ["Biens couverts : bâtiment, mobilier, matériel, stocks", "Événements garantis et extensions", "Plafonds et franchises par garantie", "Mesures de prévention exigées par l’assureur"]),
            ("02", "Évaluer correctement ses valeurs",
             ["Une sous-assurance — déclarer une valeur inférieure à la valeur réelle — peut entraîner l’application d’une règle proportionnelle et réduire l’indemnisation. Les stocks d’un commerce ou d’un entrepôt doivent être évalués à leur valeur maximale, pas à leur moyenne annuelle."],
             ["Inventaire du matériel à la valeur de remplacement", "Valeur maximale des stocks", "Biens loués ou appartenant à des tiers", "Actualisation du contrat en cas d’investissement"]),
            ("03", "Coordonner la multirisque avec les autres contrats",
             ["Véhicules, transport de marchandises, cyber risques et prévoyance des salariés relèvent d’autres contrats. Vérifier les frontières entre garanties évite les doublons et les lacunes : par exemple, le matériel transporté dans un véhicule n’est pas couvert par l’assurance automobile."],
             ["Matériel utilisé hors des locaux", "Flotte et biens transportés", "Données et systèmes informatiques", "Salariés et prévoyance collective"]),
        ],
        checklist=["Liste et valeur des biens à assurer", "Surface et configuration des locaux", "Nature des activités exercées", "Mesures de prévention et contrôles récents"],
        faq=[
            ("Tous les sinistres sont-ils couverts par une multirisque ?", "Non : seuls les événements et dommages prévus au contrat sont couverts, dans la limite des plafonds et franchises. Lisez les exclusions."),
            ("La perte d’exploitation est-elle incluse ?", "Elle est souvent proposée en option ou en extension. Vérifiez sa présence, son mode de calcul et sa durée d’indemnisation."),
            ("La multirisque couvre-t-elle mon véhicule professionnel ?", "Non : les véhicules relèvent d’une assurance automobile spécifique. Certaines extensions peuvent couvrir le matériel transporté, selon les conditions."),
        ],
    ),
    "locaux-biens-professionnels.html": dict(
        cards_title="Selon le type de local ou de bien",
        cards_intro="Les attentes d’assurance varient selon le local occupé et les biens qu’il contient.",
        cards=[
            ("local-commercial.html", "01", "Local commercial"),
            ("entrepot.html", "02", "Entrepôt et stockage"),
            ("bureaux.html", "03", "Bureaux"),
            ("usine-locaux-industriels.html", "04", "Usine et locaux industriels"),
            ("pno-professionnel.html", "05", "Propriétaire non occupant"),
            ("materiel-marchandises.html", "06", "Matériel et marchandises"),
        ],
        sections=[
            ("01", "Bâtiment, aménagements et biens mobiliers",
             ["L’assurance des locaux professionnels distingue le bâtiment et les aménagements (qui peuvent incomber au bailleur), le mobilier, le matériel et les stocks. Selon le bail, le locataire doit assurer les risques locatifs et les aménagements qu’il a réalisés.",
              "Les biens confiés par des clients ou pris en location doivent être distingués : ils ne sont pas couverts par défaut."],
             ["Répartition bailleur / locataire prévue au bail", "Aménagements réalisés et leur valeur", "Biens loués ou confiés", "Valeurs de reconstruction ou de remplacement"]),
            ("02", "Choisir des garanties adaptées au risque",
             ["Un local de bureaux n’a pas les mêmes risques qu’un entrepôt de marchandises ou qu’un atelier. Incendie, dégâts des eaux, vol, vandalisme, bris de glace et événements climatiques figurent parmi les garanties courantes ; la perte d’exploitation complète la couverture en cas d’arrêt d’activité.",
              "Les mesures de prévention (alarme, détection, extincteurs, entretien électrique) peuvent conditionner les garanties ou les franchises."],
             ["Étendre la garantie aux existants et aux biens extérieurs", "Prévoir la perte d’exploitation", "Vérifier les limites par sinistre et par local", "Conserver les rapports de vérification"]),
        ],
        checklist=["Type de local et mode d’occupation", "Inventaire et valeurs des biens", "Aménagements et biens confiés", "Mesures de prévention et historique de sinistres"],
        faq=[
            ("Suis-je assuré si je loue mes locaux ?", "Le bail fixe les obligations d’assurance. Le locataire assure généralement les risques locatifs et ses biens ; le propriétaire peut souscrire une assurance propriétaire non occupant."),
            ("Les travaux d’aménagement sont-ils couverts ?", "Ils doivent être déclarés ou inclus dans les valeurs assurées. Signalez les aménagements importants à votre assureur."),
            ("Et si le local est inoccupé plusieurs mois ?", "Certains contrats prévoient des conditions ou des limitations en cas de vacance prolongée. Vérifiez les clauses applicables."),
        ],
    ),
    "vehicules-professionnels-flotte.html": dict(
        cards_title="Les contrats véhicules et transport",
        cards_intro="Chaque page détaille un usage ou un type de contrat.",
        cards=[
            ("auto-utilitaire.html", "01", "Auto et utilitaire professionnel"),
            ("flotte-automobile.html", "02", "Flotte automobile"),
            ("marchandises-transportees.html", "03", "Marchandises transportées"),
            ("transport-logistique.html", "04", "Transport et logistique"),
            ("taxi-vtc.html", "05", "Taxi et VTC"),
            ("garages-automobile.html", "06", "Garages et automobile"),
        ],
        sections=[
            ("01", "Véhicules du parc : un socle obligatoire et des options",
             ["La responsabilité civile du véhicule est obligatoire pour tous les véhicules à moteur. Les garanties dommages (tous risques, vol, incendie, bris de glace) et l’assistance sont optionnelles mais souvent indispensables pour un véhicule de travail.",
              "L’usage professionnel, le nombre de conducteurs et l’activité exercée conditionnent les garanties : un usage non déclaré peut être exclu."],
             ["Inventaire des véhicules, valeurs et usages", "Conducteurs et conditions de permis", "Véhicules loués, en leasing ou mis à disposition", "Sinistralité et franchises"]),
            ("02", "Ce que l’assurance du véhicule ne couvre pas",
             ["Le véhicule et son contenu relèvent de contrats distincts : le matériel professionnel transporté, les marchandises livrées ou les échantillons ne sont pas couverts par l’assurance automobile. Une garantie dédiée (biens transportés ou marchandises transportées) s’avère nécessaire.",
              "Les dommages aux locaux ou aux biens des clients lors d’une intervention relèvent de la responsabilité civile exploitation."],
             ["Matériel transporté dans le véhicule", "Marchandises livrées", "Remorques et engins", "Véhicules de courtoisie ou de prêt"]),
            ("03", "Flotte et gestion au quotidien",
             ["Dès que plusieurs véhicules sont utilisés, un contrat flotte simplifie le suivi : un interlocuteur, des garanties homogènes et un inventaire mis à jour à chaque entrée ou sortie de véhicule. Le suivi de la sinistralité et la déclaration des conducteurs restent des obligations de l’entreprise."],
             ["Procédure d’entrée et de sortie des véhicules", "Gestion des sinistres et des cartes grises", "Prévention (contrôles, entretien, formation)", "Échéances et renouvellements"]),
        ],
        checklist=["Liste des véhicules et usages réels", "Conducteurs réguliers et occasionnels", "Matériel ou marchandises transportés", "Historique de sinistralité"],
        faq=[
            ("Mon assurance auto personnelle suffit-elle pour un usage professionnel ?", "Non en général : l’usage professionnel doit être déclaré. Un sinistre survenu dans le cadre d’un usage non déclaré peut ne pas être couvert."),
            ("Mes outils sont-ils couverts dans le véhicule ?", "En général non : l’assurance auto couvre le véhicule, pas son contenu professionnel. Vérifiez une garantie dédiée aux biens transportés."),
            ("Comment déclarer un nouveau véhicule dans une flotte ?", "Selon les modalités du contrat flotte (déclaration immédiate ou relevé périodique). Respectez les délais prévus pour éviter une période sans garantie."),
        ],
    ),
    "cyber-risques-professionnels.html": dict(
        cards_title="Risques numériques et protections associées",
        cards_intro="La cyberassurance complète les protections classiques de l’entreprise.",
        cards=[
            ("e-commerce.html", "01", "E-commerce"),
            ("freelance-informatique.html", "02", "Freelance informatique"),
            ("agence-communication.html", "03", "Agence de communication"),
            ("services-conseil.html", "04", "Services, conseil et numérique"),
            ("protection-juridique.html", "05", "Protection juridique professionnelle"),
            ("prevention-risques.html", "06", "Prévention des risques"),
        ],
        sections=[
            ("01", "Les incidents numériques à anticiper",
             ["Rançongiciel, intrusion, usurpation d’identité, fraude au virement, fuite de données, panne ou indisponibilité d’un service en ligne : les incidents peuvent toucher la trésorerie, l’activité et l’image de l’entreprise.",
              "La cyberassurance peut couvrir les frais de gestion d’incident, la restauration des systèmes, la perte d’exploitation liée à l’indisponibilité et les conséquences de la violation de données, selon les plafonds et exclusions du contrat."],
             ["Frais d’expertise et de notification", "Perte d’exploitation et frais supplémentaires", "Rançon : traitement contractuel et limites", "Extension aux prestataires et au cloud (selon contrat)"]),
            ("02", "Prévenir avant d’assurer",
             ["Les assureurs attendent des mesures de sécurité de base : sauvegardes déconnectées et testées, double authentification, gestion des comptes et des droits, mises à jour, sensibilisation des équipes et procédure de réponse à incident.",
              "Plusieurs mesures conditionnent l’indemnisation : leur absence peut entraîner une réduction ou un refus de garantie."],
             ["Sauvegardes et plan de restauration", "Gestion des accès et des prestataires", "Formation et procédures internes", "Déclaration des incidents à la CNIL et aux personnes concernées le cas échéant"]),
            ("03", "Articulation avec les autres contrats",
             ["La responsabilité civile professionnelle couvre les dommages causés à un client par la prestation ; la cyberassurance couvre les incidents de sécurité et leurs conséquences internes. La multirisque peut couvrir la reconstruction de documents ou la perte de moyens techniques, avec des limites."],
             ["Éviter les doublons entre contrats", "Vérifier la couverture des données hébergées par des tiers", "Déclaration des sous-traitants critiques", "Plafonds adaptés aux risques réels"]),
        ],
        checklist=["Systèmes et données sensibles", "Accès clients, prestataires et cloud", "Mesures de sécurité et sauvegardes", "Incidents et tentatives déjà constatés"],
        faq=[
            ("Une cyberassurance remplace-t-elle la sécurité informatique ?", "Non : elle complète les mesures techniques et organisationnelles. L’absence de mesures de base peut limiter ou annuler l’indemnisation."),
            ("Les dommages causés à un client par une faille de mon site sont-ils couverts ?", "Ils peuvent relever de la responsabilité civile professionnelle ou de la cyberassurance selon la nature du dommage et les contrats souscrits. Vérifiez l’articulation des garanties."),
            ("Faut-il déclarer un incident à la CNIL ?", "Selon la nature et la gravité de la violation de données, des obligations de notification à la CNIL et aux personnes concernées peuvent s’appliquer. Vérifiez votre situation."),
        ],
    ),
    "complementaire-sante-collective.html": dict(
        cards_title="Protection sociale des salariés",
        cards_intro="La complémentaire santé collective s’articule avec d’autres dispositifs.",
        cards=[
            ("assurance-salaries.html", "01", "Protection des salariés"),
            ("prevoyance-collective.html", "02", "Prévoyance collective"),
            ("epargne-salariale.html", "03", "Épargne salariale"),
            ("retraite-collective.html", "04", "Retraite collective"),
            ("complementaire-sante-dirigeant.html", "05", "Complémentaire santé du dirigeant"),
            ("assurances-obligatoires.html", "06", "Assurances obligatoires"),
        ],
        sections=[
            ("01", "L’obligation de proposer une complémentaire santé",
             ["En France, les employeurs du secteur privé doivent en principe proposer une complémentaire santé collective à leurs salariés et financer au moins la moitié de la cotisation. Des cas de dispense sont prévus par les textes, notamment pour certains salariés déjà couverts ou en contrat court.",
              "Les dispositions de la convention collective ou de l’accord d’entreprise peuvent prévoir des garanties ou des conditions spécifiques."],
             ["Salariés concernés et cas de dispense", "Part employeur et part salarié", "Formalisation (décision unilatérale ou accord)", "Maintien de la couverture après le départ des salariés (portabilité)"]),
            ("02", "Construire le cahier des charges",
             ["Le contrat doit équilibrer le niveau de couverture, le coût, l’étendue du réseau et la qualité de gestion. Les assures de base reposent sur un panier de soins minimal, complété par des garanties optionnelles (optique, dentaire, médecines douces, prévention) et, parfois, par des options pour les ayants droit."],
             ["Niveau de garanties souhaité et comparaison des cotisations", "Réseau de soins et tiers payant", "Options pour les familles et ayants droit", "Services (prévention, aide, téléconsultation)"]),
            ("03", "Le lien avec la prévoyance",
             ["Complémentaire santé et prévoyance collective sont souvent portées par le même interlocuteur. La prévoyance complète les indemnités journalières et prévoit des garanties en cas d’invalidité ou de décès ; elle consiste à vérifier les deux volets ensemble."],
             ["Garanties d’arrêt de travail et droits de l’employeur", "Invalidité et décès", "Convention collective applicable", "Renouvellement et mise en concurrence"]),
        ],
        checklist=["Effectif et catégories de salariés", "Convention collective et accord applicable", "Garanties et budget actuels", "Départs et arrivées à anticiper"],
        faq=[
            ("Puis-je imposer une complémentaire santé à mes salariés ?", "L’employeur met en place la couverture par décision unilatérale ou accord ; les salariés peuvent bénéficier de dispenses prévues par les textes. Vérifiez les conditions avec votre conseil."),
            ("Les anciens salariés sont-ils couverts ?", "La portabilité peut permettre le maintien de la couverture pendant une durée et selon des conditions prévues par les textes et l’accord applicable."),
            ("Puis-je changer de contrat chaque année ?", "Les modalités de renouvellement et de résiliation dépendent du contrat et des textes applicables. Anticipez l’échéance et respectez le délai de préavis."),
        ],
    ),
    "assurance-professionnels.html": dict(
        cards_title="Explorer par métier ou par secteur",
        cards_intro="Chaque page détaille les risques d’un métier ou d’un secteur.",
        cards=[
            ("btp.html", "01", "Bâtiment et travaux publics"),
            ("commerces.html", "02", "Commerce de proximité"),
            ("hotellerie-restauration.html", "03", "Hôtellerie et restauration"),
            ("industrie.html", "04", "Industrie"),
            ("services-conseil.html", "05", "Services, conseil et numérique"),
            ("agriculture.html", "06", "Agriculture"),
        ],
        sections=[
            ("01", "Les familles de risques par métier",
             ["Chaque métier concentre des risques particuliers : responsabilité liée à des travaux pour les métiers du bâtiment, dommages aux biens et perte d’exploitation pour les commerces, accidents et interruptions pour l’industrie, erreurs de conseil pour les services. Les obligations réglementaires varient également d’une profession à l’autre.",
              "La description de l’activité réelle, des techniques et des équipements utilisés détermine les garanties proposées par l’assureur."],
             ["Activités réellement exercées et techniques employées", "Locaux, matériel, véhicules, salariés", "Obligations réglementaires propres au métier", "Sous-traitance et intérim"]),
            ("02", "Les protections à examiner dans l’ordre",
             ["Trois questions aident à prioriser : que se passe-t-il si je cause un dommage à un tiers (responsabilité civile) ? Que se passe-t-il si mes biens sont détruits (multirisque) ? Que se passe-t-il si je suis arrêté ou si je dois fermer (prévoyance, perte d’exploitation) ?",
              "La protection sociale du dirigeant et celle des salariés complètent ce socle ; elles dépendent du statut et du régime applicable."],
             ["Responsabilité civile professionnelle et exploitation", "Biens, locaux, véhicules", "Perte d’exploitation", "Santé, prévoyance et retraite"]),
        ],
        checklist=["Secteur et activités détaillées", "Effectif et statut du dirigeant", "Valeurs et équipements", "Contrats et obligations déjà en place"],
        faq=[
            ("Mon métier a-t-il des assurances obligatoires ?", "Cela dépend des activités. Certaines professions réglementées (santé, bâtiment, transport, immobilier…) sont soumises à des obligations d’assurance. Vérifiez votre réglementation ou consultez la page Assurances obligatoires."),
            ("Comment choisir entre plusieurs offres ?", "Comparez les garanties réellement incluses, les plafonds, les franchises, les exclusions et les obligations de prévention, pas seulement la cotisation."),
            ("Puis-je assurer plusieurs métiers sur un même contrat ?", "Selon l’assureur, un contrat peut couvrir plusieurs activités à condition qu’elles soient déclarées. Toute modification doit être signalée."),
        ],
    ),
    "assurance-entreprise.html": dict(
        cards_title="Explorer par taille et par risque",
        cards_intro="Les besoins évoluent avec la taille, les sites et l’activité de l’entreprise.",
        cards=[
            ("micro-entrepreneurs.html", "01", "Micro-entrepreneurs et freelances"),
            ("creation-entreprise.html", "02", "Créateurs d’entreprise"),
            ("tpe-pme.html", "03", "TPE et PME"),
            ("eti-grandes-entreprises.html", "04", "ETI et grandes entreprises"),
            ("assurance-multirisque-professionnelle.html", "05", "Multirisque professionnelle"),
            ("cyber-risques-professionnels.html", "06", "Cyber risques"),
        ],
        sections=[
            ("01", "Les risques qui évoluent avec l’entreprise",
             ["Une entreprise qui grandit ajoute des salariés, des sites, des véhicules, des clients plus exigeants et des engagements contractuels. Les risques évoluent en même temps : responsabilité vis-à-vis des clients et des salariés, dépendance à des systèmes informatiques, exposition à l’international.",
              "Les garanties doivent être revues à chaque étape : recrutement, nouveau local, nouveau matériel, nouveau marché."],
             ["Étapes de croissance et événements déclencheurs", "Obligations des contrats clients et des marchés", "Sites multiples et dépendances critiques", "Salariés et prévoyance collective"]),
            ("02", "Structurer et coordonner les contrats",
             ["Une entreprise associe souvent plusieurs contrats : multirisque, responsabilité civile professionnelle, flotte, cyber, prévoyance, assurance-crédit. Un inventaire des garanties existantes permet d’éviter les lacunes et les doublons, et de présenter un dossier cohérent aux assureurs."],
             ["Inventaire des contrats et échéances", "Synthèse des plafonds et franchises", "Procédure de déclaration des sinistres", "Révision annuelle des besoins"]),
        ],
        checklist=["Activité et ancienneté", "Sites, effectif et chiffre d’affaires", "Contrats existants et échéances", "Sinistralité et projets à venir"],
        faq=[
            ("Quelles assurances sont indispensables pour une entreprise ?", "Cela dépend de l’activité et des obligations réglementaires. La responsabilité civile et l’assurance des biens sont les socles les plus courants ; la prévoyance et la perte d’exploitation complètent selon les risques."),
            ("Faut-il revoir ses contrats chaque année ?", "Une revue annuelle est recommandée : elle permet d’actualiser les valeurs, les activités et les garanties avant l’échéance."),
            ("Comment gérer plusieurs assureurs ?", "En centralisant les contrats, les échéances et les attestations, et en vérifiant la cohérence des plafonds et des exclusions entre les contrats."),
        ],
    ),
    "comparatifs.html": dict(
        cards_title="Guides pour préparer votre choix",
        cards_intro="Des repères méthodologiques pour comparer les offres sur des critères vérifiables.",
        cards=[
            ("rc-pro-ou-multirisque.html", "01", "RC pro ou multirisque ?"),
            ("prix-assurance-pro.html", "02", "Ce qui fait varier le prix"),
            ("assurances-obligatoires.html", "03", "Assurances obligatoires"),
            ("glossaire.html", "04", "Glossaire de l’assurance"),
            ("prevention-risques.html", "05", "Prévention des risques"),
            ("changer-assurance-professionnelle.html", "06", "Changer d’assurance professionnelle"),
        ],
        sections=[
            ("01", "Comparer sur des critères objectifs",
             ["Un comparatif utile part de votre situation, pas d’un classement générique. Les critères à mettre en regard sont le périmètre des garanties, les plafonds par sinistre et par année, les franchises, les exclusions, les obligations de prévention, la qualité de gestion et les services inclus.",
              "Le prix n’a de sens qu’à couverture équivalente : une cotisation plus basse peut cacher des plafonds réduits ou des exclusions importantes."],
             ["Tableau des garanties et plafonds", "Franchises et délais d’indemnisation", "Exclusions et conditions de prévention", "Services : assistance, gestion des sinistres, interlocuteur"]),
            ("02", "Étapes d’une mise en concurrence",
             ["Préparez un dossier unique et envoyez-le à plusieurs assureurs ou courtiers : description de l’activité, valeurs, sinistralité, garanties actuelles. Vous pourrez comparer des offres portant sur le même périmètre et poser les mêmes questions à chacun."],
             ["Dossier commun envoyé à tous", "Questions écrites identiques", "Analyse à couverture équivalente", "Vérification des conditions générales avant signature"]),
        ],
        checklist=["Besoin et risques prioritaires identifiés", "Niveaux de garanties et plafonds souhaités", "Documents : bilan, inventaire, sinistralité", "Échéance du contrat actuel et préavis"],
        faq=[
            ("Un comparatif peut-il désigner la meilleure assurance ?", "Non : la meilleure offre dépend de votre situation, de vos priorités et des conditions réelles des contrats. Un comparatif aide à poser les bonnes questions."),
            ("À partir de combien d’offres une comparaison est-elle utile ?", "Dès deux offres, à condition de les comparer sur un périmètre identique et de lire les conditions générales."),
            ("Puis-je me faire accompagner ?", "Vous pouvez consulter un courtier ou un conseiller, qui reste rémunéré selon des modalités qu’il doit vous préciser. ComparateurPro facilite la mise en relation sans se substituer à un conseil."),
        ],
    ),
    # ------------------------------------------------------------------ P2
    "prevoyance-collective.html": dict(
        cards_title="La protection collective des salariés",
        cards_intro="La prévoyance collective s’articule avec la santé, l’épargne et la retraite.",
        cards=[
            ("complementaire-sante-collective.html", "01", "Complémentaire santé collective"),
            ("epargne-salariale.html", "02", "Épargne salariale"),
            ("retraite-collective.html", "03", "Retraite collective"),
            ("assurance-salaries.html", "04", "Protection des salariés"),
            ("assurances-obligatoires.html", "05", "Assurances obligatoires"),
            ("protection-sociale-tns.html", "06", "Protection sociale des indépendants"),
        ],
        sections=[
            ("01", "Ce que la prévoyance collective peut prévoir",
             ["Un contrat collectif de prévoyance peut compléter les indemnités journalières de la Sécurité sociale en cas d’arrêt de travail, verser un capital ou une rente en cas d’invalidité, et prévoir des garanties en cas de décès pour les salariés et leurs ayants droit.",
              "Le contenu exact, les délais de carence, les limites et les exclusions dépendent du contrat et des textes applicables."],
             ["Indemnités journalières complémentaires", "Invalidité : rente ou capital", "Décès : capital, rente éducation, rente conjoint", "Maintien de salaire et subrogation"]),
            ("02", "Obligations de l’employeur et négociation",
             ["Certaines branches professionnelles imposent une couverture de prévoyance ; des accords d’entreprise peuvent aussi la prévoir. La mise en place suit les mêmes formalités que la complémentaire santé (décision unilatérale ou accord collectif), avec une information des salariés.",
              "Les garanties doivent respecter le principe d’égalité de traitement et les règles applicables aux régimes collectifs et obligatoires."],
             ["Convention collective et accords applicables", "Catégories de salariés et garanties", "Répartition des cotisations", "Information individuelle et affichage"]),
            ("03", "Piloter le contrat dans le temps",
             ["Les garanties doivent être revues à chaque événement : embauche, départ, évolution des salaires, changement de convention collective. Le suivi des sinistres et la prévention (absentéisme, risques professionnels) permettent d’ajuster le contrat."],
             ["Revue annuelle des garanties", "Déclaration des sinistres et suivi", "Communication aux salariés", "Mise en concurrence à l’échéance"]),
        ],
        checklist=["Effectif et catégories de salariés", "Convention collective et accords en vigueur", "Garanties et cotisations actuelles", "Sinistralité et absences constatées"],
        faq=[
            ("La prévoyance collective est-elle obligatoire ?", "Elle est obligatoire lorsque la convention collective de branche ou un accord d’entreprise l’impose. Vérifiez votre convention collective et vos accords."),
            ("Un salarié peut-il refuser la prévoyance ?", "Les dispenses d’adhésion sont encadrées par les textes et dépendent de la nature du régime. Vérifiez les conditions avec votre conseil."),
            ("Quelle différence entre prévoyance collective et prévoyance individuelle du dirigeant ?", "La prévoyance collective couvre un groupe de salariés dans un cadre collectif ; le dirigeant relève d’un contrat individuel ou d’un dispositif propre à son statut."),
        ],
    ),
    "epargne-salariale.html": dict(
        cards_title="Épargne et retraite des salariés",
        cards_intro="Les dispositifs d’épargne salariale se combinent avec la retraite collective.",
        cards=[
            ("retraite-collective.html", "01", "Retraite collective"),
            ("prevoyance-collective.html", "02", "Prévoyance collective"),
            ("assurance-salaries.html", "03", "Protection des salariés"),
            ("per-individuel.html", "04", "PER individuel"),
            ("gestion-patrimoine-dirigeants.html", "05", "Gestion de patrimoine des dirigeants"),
            ("assurance-entreprise.html", "06", "Assurances pour les entreprises"),
        ],
        sections=[
            ("01", "Les dispositifs courants",
             ["L’épargne salariale regroupe l’intéressement, la participation et les plans d’épargne (PEE, PERCO ou PER d’entreprise collectif). Ces dispositifs permettent d’associer les salariés aux résultats ou à la performance de l’entreprise et de constituer une épargne, avec un cadre fiscal et social encadré.",
              "Les règles de mise en place, d’abondement et de déblocage dépendent de la taille de l’entreprise, des accords et des textes applicables."],
             ["Intéressement et participation", "Plan d’épargne entreprise et PER collectif", "Abondement de l’employeur", "Cas de déblocage anticipé"]),
            ("02", "Mise en place et information des salariés",
             ["Selon l’effectif, la mise en place peut nécessiter un accord, l’intervention des représentants du personnel et l’information des salariés. Les sommes sont affectées sur des supports d’épargne dont les performances ne sont pas garanties, sauf dispositif spécifique."],
             ["Accord ou décision applicable", "Information individuelle et collective", "Choix des supports par les salariés", "Frais et gestion des avoirs"]),
            ("03", "Articulation avec la retraite",
             ["L’épargne salariale peut compléter la préparation de la retraite, notamment via un PER collectif. Il convient de distinguer les versements, les avantages fiscaux et sociaux, et les conditions de sortie, qui varient selon les dispositifs et la situation de chacun."],
             ["Supports et horizon de placement", "Fiscalité et cotisations sociales", "Conditions de sortie", "Coordination avec le PER individuel"]),
        ],
        checklist=["Effectif de l’entreprise", "Dispositifs déjà en place", "Objectifs d’épargne et horizon", "Accord d’entreprise ou convention applicable"],
        faq=[
            ("L’épargne salariale est-elle obligatoire ?", "La participation s’applique selon les seuils d’effectif prévus par les textes ; l’intéressement et les plans d’épargne sont facultatifs et supposent un accord ou une décision dans le cadre prévu."),
            ("Les sommes sont-elles garanties ?", "Les avoirs placés sur des supports en unités de compte peuvent varier à la baisse. Seuls certains supports garantis ou fonds en euros offrent une protection du capital, selon le contrat."),
            ("Quand peut-on débloquer son épargne ?", "En principe à l’échéance ou lors de certains événements prévus par les textes (mariage, naissance, achat de résidence, rupture du contrat de travail…). Vérifiez les conditions applicables."),
        ],
    ),
    "retraite-collective.html": dict(
        cards_title="Épargne et retraite",
        cards_intro="La retraite collective complète les dispositifs individuels.",
        cards=[
            ("epargne-salariale.html", "01", "Épargne salariale"),
            ("per-individuel.html", "02", "PER individuel"),
            ("gestion-patrimoine-dirigeants.html", "03", "Gestion de patrimoine des dirigeants"),
            ("assurance-salaries.html", "04", "Protection des salariés"),
            ("assurance-entreprise.html", "05", "Assurances pour les entreprises"),
            ("prevoyance-collective.html", "06", "Prévoyance collective"),
        ],
        sections=[
            ("01", "Les dispositifs de retraite collective",
             ["Les dispositifs de retraite collective permettent à l’entreprise de mettre en place une épargne en vue de la retraite pour ses salariés (régimes de retraite supplémentaire, PER d’entreprise collectif). L’entreprise peut verser des contributions, selon les règles propres au dispositif.",
              "Les modalités de versement, de gestion, de sortie et de fiscalité varient selon le dispositif retenu et la situation des bénéficiaires."],
             ["Dispositifs ouverts aux salariés et au dirigeant", "Versements de l’entreprise et des salariés", "Supports et horizon de placement", "Conditions de sortie et fiscalité"]),
            ("02", "Critères de choix pour l’entreprise",
             ["La mise en place d’un dispositif de retraite collective demande de définir l’objectif (fidélisation, complément de retraite), le budget, les bénéficiaires et les supports. Les frais de gestion, la qualité de l’information et le suivi des placements sont des critères importants."],
             ["Bénéficiaires et conditions d’ancienneté", "Budget et abondement", "Choix et suivi des supports", "Information et accompagnement des bénéficiaires"]),
        ],
        checklist=["Objectif du dispositif", "Bénéficiaires et catégories", "Budget de l’entreprise", "Dispositifs épargne salariale existants"],
        faq=[
            ("Le dirigeant peut-il bénéficier d’un dispositif de retraite collective ?", "Cela dépend de son statut et du dispositif choisi. Certains dispositifs sont réservés aux salariés ; le dirigeant dispose par ailleurs du PER individuel et d’autres solutions."),
            ("Les versements sont-ils obligatoires pour l’employeur ?", "L’entreprise s’engage par l’acte de mise en place du dispositif. Le niveau de contribution est fixé dans cet acte et doit être respecté."),
            ("Peut-on récupérer son épargne avant la retraite ?", "Les conditions de sortie anticipée sont encadrées par les textes et le contrat. Vérifiez-les avant d’adhérer."),
        ],
    ),
    "assurance-associations.html": dict(
        cards_title="Protéger l’association et ses activités",
        cards_intro="Selon l’objet de l’association, les protections utiles diffèrent.",
        cards=[
            ("assurance-acteurs-sport.html", "01", "Acteurs du sport"),
            ("protection-juridique.html", "02", "Protection juridique professionnelle"),
            ("locaux-biens-professionnels.html", "03", "Locaux et biens professionnels"),
            ("responsabilite-civile-professionnelle.html", "04", "Responsabilité civile professionnelle"),
            ("assurance-salaries.html", "05", "Protection des salariés"),
            ("assurances-obligatoires.html", "06", "Assurances obligatoires"),
        ],
        sections=[
            ("01", "Les activités qui appellent des garanties spécifiques",
             ["Une association qui organise des événements, accueille du public, encadre des activités sportives ou culturelles, ou gère des locaux expose des risques variés : responsabilité vis-à-vis des participants, des bénévoles et des tiers, dommages aux biens, annulation d’événement.",
              "Les assureurs demandent de décrire les activités déclarées et les personnes accueillies, car le périmètre des garanties dépend de ces éléments."],
             ["Événements et activités régulières", "Public accueilli et mineurs", "Bénévoles et salariés", "Locaux utilisés et matériel"]),
            ("02", "Bénévoles, dirigeants et salariés",
             ["Les bénévoles peuvent être couverts par la responsabilité civile de l’association et par des garanties accidents spécifiques. Les dirigeants associatifs peuvent voir leur responsabilité engagée dans le cadre de leurs fonctions ; des garanties adaptées existent. Les salariés relèvent, eux, d’une protection sociale et de contrats collectifs."],
             ["Déclarations d’activités et de participants", "Couverture des bénévoles", "Responsabilité des dirigeants", "Salariés et prévoyance collective"]),
        ],
        checklist=["Objet et activités de l’association", "Événements et public accueilli", "Locaux et biens utilisés", "Bénévoles, dirigeants et salariés"],
        faq=[
            ("Les bénévoles sont-ils automatiquement couverts ?", "Pas nécessairement : la couverture dépend du contrat et de la nature de l’activité. Vérifiez les garanties de responsabilité civile et les garanties accidents."),
            ("Une association doit-elle s’assurer pour organiser un événement ?", "C’est fortement recommandé et parfois exigé par le lieu d’accueil ou les partenaires. Déclarez l’événement si le contrat le prévoit."),
            ("Les dirigeants bénévoles sont-ils responsables personnellement ?", "Leur responsabilité peut être engagée dans le cadre de leurs fonctions. Des garanties spécifiques peuvent être souscrites pour les protéger."),
        ],
    ),
    "assurance-franchises.html": dict(
        cards_title="Réseaux et points de vente",
        cards_intro="Le contrat de franchise et les assurances se lisent ensemble.",
        cards=[
            ("commerces.html", "01", "Commerce de proximité"),
            ("local-commercial.html", "02", "Local commercial"),
            ("assurance-multirisque-professionnelle.html", "03", "Multirisque professionnelle"),
            ("responsabilite-civile-professionnelle.html", "04", "Responsabilité civile professionnelle"),
            ("restaurant.html", "05", "Risques propres à un commerce"),
            ("assurance-entreprise.html", "06", "Assurances pour les entreprises"),
        ],
        sections=[
            ("01", "Les exigences du contrat de franchise",
             ["Un contrat de franchise définit souvent les assurances que le franchisé doit souscrire : multirisque, responsabilité civile exploitation, parfois véhicule ou garanties spécifiques, avec des plafonds minimum et l’obligation de transmettre une attestation au franchiseur.",
              "Le franchiseur peut lui-même porter des garanties pour le réseau ou exiger une couverture homogène, ce qui impose de vérifier la cohérence entre les contrats."],
             ["Clauses d’assurance du contrat de franchise", "Plafonds et garanties minimum exigés", "Attestations à fournir et fréquence", "Garanties portées par le franchiseur"]),
            ("02", "Les risques propres à chaque point de vente",
             ["Le franchisé reste responsable de son exploitation : locaux, stocks, salariés, clients, sinistralité. Les risques diffèrent selon l’activité du réseau (restauration, commerce, services) et l’emplacement des points de vente."],
             ["Activités autorisées par le contrat", "Locaux, enseigne et aménagements", "Stocks et perte d’exploitation", "Salariés et clients"]),
             ("03", "Coordonner réseau et points de vente",
              ["Pour un réseau, la comparaison des offres doit porter sur le respect des exigences du franchiseur, l’homogénéité des garanties et la qualité de la gestion des sinistres. Un point de vente isolé n’a pas les mêmes contraintes qu’un réseau multi-sites."],
              ["Grille commune de garanties", "Gestion centralisée ou locale des sinistres", "Suivi des attestations", "Échéances et renouvellements"]),
        ],
        checklist=["Contrat de franchise et annexes d’assurance", "Activité et surface du point de vente", "Exigences du franchiseur", "Sinistralité et garanties actuelles"],
        faq=[
            ("Dois-je utiliser l’assureur du franchiseur ?", "Le contrat de franchise peut l’imposer ou laisser le franchisé libre, sous réserve de respecter les garanties minimales. Vérifiez les clauses applicables."),
            ("Le franchiseur est-il responsable des dommages de mon point de vente ?", "Chaque partie répond de ses propres obligations. Les répartitions de responsabilité dépendent du contrat et des circonstances ; une assurance adaptée reste nécessaire."),
            ("Que se passe-t-il si mes garanties ne respectent pas le contrat de franchise ?", "Le franchiseur peut demander la mise en conformité ou appliquer les sanctions prévues au contrat. Vérifiez les clauses et transmettez les attestations demandées."),
        ],
    ),
}


def build_block(cfg):
    parts = ['<div ' + MARKER + '>']
    parts.append(site_common.cards_html("LES SOLUTIONS À EXAMINER", cfg["cards_title"], cfg["cards_intro"], cfg["cards"]))
    parts.append(site_common.details_html(cfg["sections"]))
    parts.append(site_common.checklist_html("Ce que l’assureur devra comprendre de votre situation", cfg["checklist"]))
    parts.append(site_common.faq_html("Questions fréquentes", cfg["faq"]))
    parts.append("</div>")
    return "\n".join(parts)


def main():
    changed = 0
    for file, cfg in ENRICH.items():
        path = os.path.join(SITE, file)
        if not os.path.exists(path):
            print("ABSENT:", file)
            continue
        s = open(path, encoding="utf-8").read()
        if MARKER in s:
            print("déjà enrichi:", file)
            continue
        m = re.search(r'<section class="topic-related">', s)
        if not m:
            print("pas de section topic-related:", file)
            continue
        anchor = m.start()
        if file == "comparatifs.html":
            m2 = re.search(r'<section class="container compare-faq"', s)
            if m2:
                anchor = m2.start()
        s = s[:anchor] + build_block(cfg) + "\n" + s[anchor:]
        open(path, "w", encoding="utf-8", newline="\n").write(s)
        changed += 1
        print("enrichi:", file)
    print(f"{changed} page(s) enrichie(s).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
