#!/usr/bin/env python3
"""Enrichit 13 pages existantes « fines » (189–224 mots visibles) sans changer leur URL.

Ces pages sont des pages existantes antérieures au développement (hors générateur) qui
n'avaient pas été retenues dans tools/enrich_thin_pages.py. Le script insère, avant la
section « POUR ALLER PLUS LOIN » (section.topic-related) :
  - une grille de cartes « LES SOLUTIONS À EXAMINER » (page-solutions / jump-grid) ;
  - des sections détaillées (page-details / detail-section) ;
  - un bloc checklist (topic-detail) ;
  - une FAQ (page-faq).

Idempotent : une page contenant déjà le marqueur `data-enrichi="v2"` est ignorée.
Contenus généraux uniquement : aucune garantie, aucun tarif, aucun partenaire, aucun
chiffre d'offre n'est affirmé (règle « ne rien inventer »).

Usage : python3 tools/enrich_p2_pages.py
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import site_common

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site-assurances_02")
MARKER = 'data-enrichi="v2"'

ENRICH = {
    # ------------------------------------------------------------------ Assurances-crédit
    "assurance-credit-export.html": dict(
        cards_title="Situations à examiner selon votre activité",
        cards_intro="Chaque page ci-dessous précise un aspect distinct de la sécurisation de votre trésorerie.",
        cards=[
            ("assurance-credit.html", "01", "Assurance-crédit : principes"),
            ("assurance-credit-impayes.html", "02", "Garantie contre les impayés"),
            ("fraude-cyberfraude-entreprise.html", "03", "Fraude et cyberfraude"),
            ("cautions-garanties-professionnelles.html", "04", "Cautions et garanties professionnelles"),
            ("marchandises-transportees.html", "05", "Marchandises transportées"),
            ("assurance-entreprise.html", "06", "Assurances pour les entreprises"),
        ],
        sections=[
            ("01", "Ce que recouvre le risque à l’export",
             ["Une opération d’exportation expose à des risques de nature différente selon le client, le pays, le moyen de paiement et la durée du délai accordé : non-paiement, retard de paiement, résiliation de la commande, mais aussi difficultés de transfert ou événements politiques lorsque le contrat le prévoit.",
              "Les conditions de paiement (acompte, crédit documentaire, lettre de crédit, virement à échéance) déterminent en grande partie l’exposition. Plus le délai accordé avant paiement est long, plus le montant en jeu peut être important au moment où le paiement devient exigible."],
             ["Pays de destination et situation du client", "Délais de paiement accordés", "Montant maximal des encours par client", "Type de contrat ou de commande exportée"]),
            ("02", "Préparer l’analyse avec l’assureur",
             ["L’assureur ou le courtier apprécie le risque à partir de votre chiffre d’affaires export, de la répartition de vos clients, des pays concernés et de votre historique d’impayés. Un dossier précis permet d’obtenir une réponse adaptée aux encours réellement à couvrir.",
              "Certaines garanties supposent une limite par client, une franchise par sinistre ou un plafond global. Ces paramètres figurent dans les conditions du contrat et doivent être confrontés à votre carnet de commandes réel."],
             ["Répartition du chiffre d’affaires par pays", "Encours par client et par échéance", "Historique des impayés et des litiges", "Procédures internes de validation des commandes"]),
            ("03", "Limiter le risque en amont",
             ["Les garanties d’assurance-crédit ne remplacent pas les vérifications commerciales : étude de la solvabilité du client, plafonds de crédit internes, suivi des encours, relances organisées et documents contractuels clairs réduisent l’exposition avant même le sinistre.",
              "Vérifiez également les obligations liées au commerce international et aux incoterms retenus : la répartition des risques entre vendeur et acheteur dépend des termes du contrat de vente."],
             ["Vérification de solvabilité des clients export", "Suivi documenté des encours", "Procédure de déclaration d’impayé", "Articulation avec le transport et les douanes"]),
        ],
        checklist=[
            "Répartition du chiffre d’affaires par pays et par client",
            "Délais de paiement accordés et encours maximaux",
            "Historique des impayés et des litiges à l’export",
            "Moyens de paiement utilisés et documents contractuels",
        ],
        faq=[
            ("L’assurance-crédit couvre-t-elle tous les impayés à l’export ?",
             "Non : les garanties et exclusions dépendent du contrat. Les creux de trésorerie liés à un litige commercial ou à une faute de l’assuré font l’objet de conditions particulières. Vérifiez les clauses applicables."),
            ("Un client étranger est-il automatiquement garanti ?",
             "Cela dépend de l’appréciation de l’assureur et des limites fixées au contrat. Certains pays, types de clients ou montants font l’objet de conditions ou d’exclusions spécifiques."),
            ("Que se passe-t-il en cas de retard de paiement ?",
             "Le délai d’attente avant indemnisation, les démarches de recouvrement et les pièces justificatives à fournir sont prévus par le contrat. Déclarez l’impayé dans les délais demandés."),
        ],
    ),
    "assurance-credit-impayes.html": dict(
        cards_title="Situations à examiner selon votre activité",
        cards_intro="Chaque page ci-dessous précise un aspect de la sécurisation de vos encours clients.",
        cards=[
            ("assurance-credit.html", "01", "Assurance-crédit : principes"),
            ("assurance-credit-export.html", "02", "Transactions à l’export"),
            ("fraude-cyberfraude-entreprise.html", "03", "Fraude et cyberfraude"),
            ("cautions-garanties-professionnelles.html", "04", "Cautions et garanties professionnelles"),
            ("tpe-pme.html", "05", "TPE et PME"),
            ("protection-activite.html", "06", "Protection de l’activité"),
        ],
        sections=[
            ("01", "Ce que recouvre le risque d’impayé",
             ["Un impayé peut résulter d’une défaillance définitive du client, d’un retard prolongé ou d’une contestation de facture. L’incidence sur la trésorerie varie selon le montant de l’encours, le nombre de clients et la capacité de l’entreprise à absorber le manque à gagner.",
              "Les contrats de garantie d’impayés s’appuient sur une limite d’encours par client et sur un délai d’attente avant indemnisation. Ces mécanismes visent à couvrir une partie du risque, pas la totalité des pertes."],
             ["Montant des encours clients", "Délais de paiement accordés", "Répartition du portefeuille clients", "Fréquence et ancienneté des retards"]),
            ("02", "Organiser le suivi des encours",
             ["Les garanties supposent souvent un suivi documenté : validation des ouvertures de crédit, surveillance des encours, relances dans les délais prévus, conservation des bons de commande, des factures et des preuves de livraison.",
              "Une procédure écrite facilite aussi la déclaration d’impayé le moment venu : un dossier complet accélère l’instruction et évite les contestations sur les pièces produites."],
             ["Procédure d’ouverture de compte client", "Tableau de suivi des encours et échéances", "Relances et mise en demeure", "Dossier type de déclaration d’impayé"]),
            ("03", "Articuler garantie et recouvrement",
             ["Une garantie d’impayés n’exonère pas de poursuivre le recouvrement : selon les contrats, des démarches amiables ou judiciaires peuvent être exigées avant indemnisation. Vérifiez les obligations à la charge de l’assuré et les délais applicables.",
              "Pour les activités où les impayés sont récurrents, une politique de crédit claire (plafonds, conditions de paiement, sanctions en cas de dépassement) complète utilement la garantie."],
             ["Conditions du contrat sur le recouvrement", "Documents à conserver pour chaque impayé", "Délais de déclaration", "Formation des équipes commerciales"]),
        ],
        checklist=[
            "Portefeuille clients et encours par échéance",
            "Historique des impayés et des relances",
            "Conditions de paiement accordées",
            "Documents contractuels et preuves de livraison",
        ],
        faq=[
            ("La garantie d’impayés couvre-t-elle tous les clients ?",
             "Non : les contrats définissent les clients ou catégories couverts, les limites par client et les exclusions. Vérifiez les conditions avant de conclure."),
            ("Quand l’indemnisation intervient-elle ?",
             "Après le délai d’attente prévu au contrat et après examen des justificatifs. Les modalités et le montant indemnisable figurent dans les conditions générales et particulières."),
            ("Que faire en cas de client qui conteste la facture ?",
             "Une facture contestée suit généralement un traitement distinct d’un impayé simple. Rassemblez les éléments de preuve et vérifiez les clauses applicables auprès de votre assureur."),
        ],
    ),
    "cautions-garanties-professionnelles.html": dict(
        cards_title="Situations à examiner selon votre activité",
        cards_intro="Chaque page ci-dessous précise un aspect de la sécurisation de vos engagements.",
        cards=[
            ("assurance-credit.html", "01", "Assurance-crédit : principes"),
            ("assurances-obligatoires.html", "02", "Assurances obligatoires selon le métier"),
            ("marchandises-transportees.html", "03", "Marchandises transportées"),
            ("construction.html", "04", "Assurance construction"),
            ("decennale.html", "05", "Assurance décennale"),
            ("tpe-pme.html", "06", "TPE et PME"),
        ],
        sections=[
            ("01", "Ce que recouvrent les cautions et garanties",
             ["Une caution ou garantie professionnelle est un engagement pris par un établissement financier ou un assureur pour garantir, envers un tiers, l’exécution d’obligations que vous avez souscrites : marché public, appel d’offres, location, engagement commercial ou travaux.",
              "Elle se distingue nettement d’un contrat d’assurance : il s’agit d’un engagement à première demande ou d’une contre-garantie, avec des conditions de mobilisation et une contrepartie financière propres au contrat de cautionnement."],
             ["Nature de l’engagement garanti", "Bénéficiaire et montant maximal", "Durée et conditions de libération", "Contre-garantie ou caution personnelle demandée"]),
            ("02", "Les situations qui appellent une caution",
             ["Les marchés publics et certains contrats privés prévoient des garanties d’engagement, de restitution d’acompte ou de bonne exécution. Les bailleurs et les donneurs d’ordre peuvent également exiger une garantie de loyer ou une caution solidaire.",
              "Les garanties de restitution d’acompte et les garanties de parfait achèvement relèvent souvent de mécanismes réglementés : vérifiez les textes applicables à votre activité et les clauses du marché."],
             ["Cahier des charges ou contrat à examiner", "Montant et durée exigés", "Échéances de libération", "Articulation avec les assurances existantes"]),
            ("03", "Préparer une demande de caution",
             ["L’organisme qui prend l’engagement examine votre situation financière, vos comptes, votre historique de marché et la nature de l’engagement. Un dossier documenté accélère la décision et permet de négocier les modalités de contre-garantie.",
              "Conservez les demandes de mise en jeu et les justificatifs de mainlevée : ils servent au suivi des engagements et à la sortie des cautions arrivées à échéance."],
             ["Comptes de l’entreprise et situation financière", "Contrats et marchés en cours", "Suivi des cautions et mainlevées", "Conditions de contre-garantie"]),
        ],
        checklist=[
            "Liste des engagements et marchés concernés",
            "Montants, durées et échéances des cautions",
            "Clauses du cahier des charges ou du contrat",
            "Contrepartie ou contre-garantie demandée",
        ],
        faq=[
            ("Une caution est-elle obligatoire pour un marché public ?",
             "Certains marchés publics prévoient une garantie d’engagement ou une garantie de restitution d’acompte dans le cahier des charges. Vérifiez les clauses du marché et les textes applicables à votre situation."),
            ("Quelle différence entre assurance et caution ?",
             "L’assurance indemnise un dommage ou un engagement selon les conditions du contrat. La caution est un engagement de paiement pris envers un bénéficiaire pour garantir une obligation. Leurs régimes juridiques et financiers diffèrent."),
            ("Comment obtenir la mainlevée d’une caution ?",
             "La libération intervient selon les modalités du contrat de cautionnement, généralement après l’extinction de l’obligation garantie. Demandez la restitution écrite et conservez les justificatifs."),
        ],
    ),
    "fraude-cyberfraude-entreprise.html": dict(
        cards_title="Situations à examiner selon votre activité",
        cards_intro="Chaque page ci-dessous précise un aspect de la protection contre la fraude et les intrusions.",
        cards=[
            ("cyber-risques-professionnels.html", "01", "Cyber risques professionnels"),
            ("assurance-credit.html", "02", "Assurance-crédit : principes"),
            ("e-commerce.html", "03", "E-commerce"),
            ("protection-activite.html", "04", "Protection de l’activité"),
            ("prevention-risques.html", "05", "Prévention des risques professionnels"),
            ("assurance-entreprise.html", "06", "Assurances pour les entreprises"),
        ],
        sections=[
            ("01", "Ce que recouvrent la fraude et la cyberfraude",
             ["La fraude au paiement suppose souvent l’usurpation d’un correspondant, d’un fournisseur ou d’un dirigeant pour obtenir un virement ou modifier des coordonnées bancaires. La cyberfraude peut prendre la forme d’un rançongiciel, d’une intrusion dans les systèmes, d’un détournement de données ou d’une indisponibilité de service.",
              "Les conséquences financières diffèrent selon l’événement : perte de fonds, frais de reconstitution des données, interruption d’activité, coûts de notification ou de gestion de crise. Les contrats d’assurance ne couvrent chacun qu’une partie de ces situations."],
             ["Coordonnées bancaires des fournisseurs et clients", "Procédures de validation des paiements", "Sauvegardes et accès informatiques", "Données sensibles et obligations de sécurité"]),
            ("02", "Réduire l’exposition avant l’incident",
             ["Des mesures simples réduisent le risque : double validation des changements de coordonnées bancaires, rappel téléphonique sur un numéro connu, sensibilisation des équipes, sauvegardes déconnectées, gestion des droits d’accès et mise à jour des systèmes.",
              "Certaines assurances exigent la mise en place de mesures de sécurité déterminées. Vérifiez ces exigences dans les conditions du contrat avant de les considérer comme acquises."],
             ["Procédure de changement de coordonnées bancaires", "Sauvegardes régulières et testées", "Gestion des comptes et des droits", "Plan de réaction en cas d’incident"]),
            ("03", "Préparer une réclamation en cas d’incident",
             ["Déclarer rapidement, conserver les journaux et courriels, identifier les comptes touchés et documenter les pertes facilitent l’instruction du dossier. Les délais de déclaration sont souvent courts en matière de fraude.",
              "Vérifiez les modalités de déclaration, les exclusions (faute intentionnelle, négligence grave, événements non prévus) et l’articulation avec votre assurance responsabilité civile ou vos contrats bancaires."],
             ["Délais de déclaration au contrat", "Journaux et preuves à conserver", "Interlocuteurs internes et externes", "Coordination avec la banque et les autorités"]),
        ],
        checklist=[
            "Procédures de validation des paiements et des RIB",
            "État des sauvegardes et des accès informatiques",
            "Historique des tentatives de fraude",
            "Plan de réaction et personnes à prévenir",
        ],
        faq=[
            ("La fraude au faux fournisseur est-elle couverte ?",
             "Cela dépend du contrat souscrit : certaines garanties « fraude » ou « cyber » prévoient des conditions et des exclusions spécifiques. Vérifiez les clauses applicables à votre situation."),
            ("Une cyber-assurance remplace-t-elle les mesures de sécurité ?",
             "Non : une assurance indemnise certains dommages dans les conditions du contrat, mais elle ne remplace pas les mesures techniques et organisationnelles nécessaires à la protection de l’entreprise."),
            ("Quels documents conserver en cas d’incident ?",
             "Courriels, échanges de messages, relevés bancaires, journaux système, captures d’écran et preuves des pertes subies. Conservez-les dès la détection de l’incident."),
        ],
    ),
    # ------------------------------------------------------------------ Outre-mer
    "sante-prevoyance-outre-mer.html": dict(
        cards_title="Situations à examiner selon votre territoire",
        cards_intro="Chaque page ci-dessous précise un aspect des protections en Outre-mer.",
        cards=[
            ("outre-mer.html", "01", "Assurances en Outre-mer"),
            ("assurance-outre-mer-territoires.html", "02", "Protéger une entreprise en Outre-mer"),
            ("protection-activite-outre-mer.html", "03", "Protection de l’activité en Outre-mer"),
            ("complementaire-sante-collective.html", "04", "Complémentaire santé collective"),
            ("prevoyance-collective.html", "05", "Prévoyance collective"),
            ("prevoyance-dirigeant.html", "06", "Prévoyance des dirigeants"),
        ],
        sections=[
            ("01", "Ce qui varie d’un territoire à l’autre",
             ["Les régimes obligatoires, les organismes de protection sociale et les conditions de prise en charge diffèrent selon les territoires d’Outre-mer. Une protection santé ou prévoyance souscrite localement doit être appréciée au regard de ces particularités.",
              "Pour un dirigeant comme pour un employeur, il s’agit d’identifier le statut des personnes concernées, la couverture obligatoire existante et le complément réellement utile sans doublon ni lacune."],
             ["Statut des personnes à couvrir", "Régime obligatoire applicable", "Salariés et ayants droit", "Garanties déjà en place"]),
            ("02", "Complémentaire santé et prévoyance",
             ["Une complémentaire santé complète les remboursements obligatoires pour les soins courants, les hospitalisations et parfois les garanties de prévention. Une garantie de prévoyance intervient en cas d’arrêt de travail, d’invalidité ou de décès pour verser un capital ou une rente selon les conditions du contrat.",
              "Le périmètre exact, les plafonds de garantie et les exclusions varient selon les contrats et les organismes. Les tarifs et conditions dépendent de l’âge, du statut, de la composition du groupe et du territoire."],
             ["Niveau de couverture souhaité", "Composition du groupe (dirigeant, salariés, familles)", "Délais de carence et exclusions", "Maintien des garanties en cas de départ"]),
            ("03", "Employeur : organiser la couverture collective",
             ["Les salariés bénéficient selon les cas d’une couverture collective obligatoire ou facultative. Un employeur qui met en place une complémentaire santé collective doit tenir compte des règles applicables localement, de la participation de l’employeur et des formalités d’adhésion.",
              "Documentez les garanties retenues et les modalités de déclaration : elles facilitent la gestion des adhésions, des ayants droit et des évolutions de contrat."],
             ["Obligations et usages locaux applicables", "Participation employeur et salariés", "Modalités d’adhésion et de sortie", "Suivi annuel des garanties et des coûts"]),
        ],
        checklist=[
            "Statut et effectif des personnes à couvrir",
            "Régime obligatoire et garanties existantes",
            "Niveau de couverture et budget envisagés",
            "Documents et déclarations demandés par l’organisme",
        ],
        faq=[
            ("Les contrats métropolitains s’appliquent-ils en Outre-mer ?",
             "Les conditions et la disponibilité des offres varient selon le territoire et l’organisme. Vérifiez directement auprès des assureurs ou courtiers compétents localement."),
            ("Un employeur doit-il proposer une complémentaire santé ?",
             "Selon le territoire et la situation de l’entreprise, des obligations ou des usages peuvent s’appliquer. Vérifiez les règles applicables à votre activité et à votre effectif."),
            ("Les garanties de prévoyance sont-elles les mêmes pour tous les salariés ?",
             "Les contrats peuvent prévoir des niveaux de garantie différents selon la catégorie de personnel. Les conditions figurent dans le contrat collectif et ses avenants."),
        ],
    ),
    "assurance-outre-mer-territoires.html": dict(
        cards_title="Situations à examiner selon votre territoire",
        cards_intro="Chaque page ci-dessous précise un aspect des protections en Outre-mer.",
        cards=[
            ("outre-mer.html", "01", "Assurances en Outre-mer"),
            ("sante-prevoyance-outre-mer.html", "02", "Santé et prévoyance en Outre-mer"),
            ("protection-activite-outre-mer.html", "03", "Protection de l’activité en Outre-mer"),
            ("risques-climatiques-outre-mer.html", "04", "Risques climatiques et naturels"),
            ("assurance-multi-etablissements.html", "05", "Assurer plusieurs établissements"),
            ("assurance-entreprise.html", "06", "Assurances pour les entreprises"),
        ],
        sections=[
            ("01", "Les spécificités d’une activité en Outre-mer",
             ["Une entreprise implantée en Outre-mer fait face à des contraintes particulières : éloignement des approvisionnements, dépendance aux transports, exposition à des événements climatiques et à des risques naturels, parfois une concentration des activités sur un même site.",
              "Ces éléments influencent l’évaluation du risque par l’assureur et le choix des garanties : multirisque professionnelle, perte d’exploitation, transport, responsabilité civile."],
             ["Localisation et exposition aux risques naturels", "Dépendance aux approvisionnements et transports", "Concentration des biens sur un site", "Activités et obligations réglementaires locales"]),
            ("02", "Construire un programme de protection",
             ["Un programme cohérent articule les garanties de dommages aux biens, la responsabilité civile liée à l’activité, la perte d’exploitation et, selon le cas, les risques naturels, le transport ou la protection des personnes.",
              "Les exclusions, les plafonds et les franchises doivent être lus au regard de votre exposition réelle. Une déclaration sincère des valeurs et des activités facilite l’indemnisation en cas de sinistre."],
             ["Évaluation des biens et des valeurs", "Garanties dommages et pertes d’exploitation", "Responsabilité civile de l’activité", "Articulation entre les différents contrats"]),
            ("03", "Gérer les sinistres et la continuité",
             ["Un plan de reprise après sinistre simple — coordonnées de l’assureur, procédure de déclaration, sauvegardes, fournisseurs de secours — limite les conséquences d’un événement climatique ou matériel.",
              "Conservez les preuves des dommages et des pertes subies. Les délais de déclaration et les justificatifs demandés figurent dans les conditions du contrat."],
             ["Procédure de déclaration de sinistre", "Inventaire des biens et des valeurs", "Plan de continuité de l’activité", "Contacts utiles sur le territoire"]),
        ],
        checklist=[
            "Localisation des sites et exposition aux risques",
            "Valeurs des biens et des stocks",
            "Activités exercées et obligations locales",
            "Contrats existants et garanties à revoir",
        ],
        faq=[
            ("Les assurances sont-elles différentes en Outre-mer ?",
             "Les offres, conditions et disponibilités varient selon le territoire. Il est utile de vérifier directement auprès des assureurs ou courtiers compétents pour votre localisation."),
            ("La perte d’exploitation est-elle systématiquement couverte ?",
             "Non : elle fait l’objet d’une garantie distincte ou d’une option, avec des conditions de délai et de calcul propres. Vérifiez le contrat."),
            ("Comment assurer plusieurs sites sur un même territoire ?",
             "Plusieurs sites peuvent être déclarés dans un même programme d’assurance. Les conditions dépendent de la localisation, des biens et de l’exposition de chaque site."),
        ],
    ),
    "protection-activite-outre-mer.html": dict(
        cards_title="Situations à examiner selon votre territoire",
        cards_intro="Chaque page ci-dessous précise un aspect de la protection de votre activité en Outre-mer.",
        cards=[
            ("outre-mer.html", "01", "Assurances en Outre-mer"),
            ("assurance-outre-mer-territoires.html", "02", "Protéger une entreprise en Outre-mer"),
            ("sante-prevoyance-outre-mer.html", "03", "Santé et prévoyance en Outre-mer"),
            ("risques-climatiques-outre-mer.html", "04", "Risques climatiques et naturels"),
            ("protection-activite.html", "05", "Protection de l’activité"),
            ("assurance-multirisque-professionnelle.html", "06", "Assurance multirisque professionnelle"),
        ],
        sections=[
            ("01", "Les risques qui pèsent sur l’activité",
             ["En Outre-mer, l’activité peut être exposée à des événements climatiques (cyclones, fortes pluies, séismes selon les territoires), à des ruptures d’approvisionnement et à des contraintes logistiques importantes. Ces facteurs affectent les locaux, les stocks, les équipements et la continuité d’exploitation.",
              "L’évaluation du risque doit tenir compte de la localisation exacte du site, de la nature des biens et de la capacité à reprendre l’activité après un événement."],
             ["Exposition aux aléas climatiques", "Nature et valeur des biens", "Dépendance aux fournisseurs et aux transports", "Capacité de reprise après incident"]),
            ("02", "Les garanties à examiner en priorité",
             ["Une multirisque professionnelle couvre généralement les dommages aux biens et la responsabilité civile liée à l’activité, avec des extensions possibles (perte d’exploitation, risques naturels, matériel transporté). Les conditions et plafonds varient selon le contrat et l’assureur.",
              "Pour les activités de service ou avec du public, la responsabilité civile est un élément central. Pour les commerces et les entrepôts, les valeurs de stocks et les mesures de prévention pèsent sur les conditions d’assurance."],
             ["Biens couverts et plafonds", "Garanties optionnelles et franchises", "Mesures de prévention attendues", "Responsabilité civile et défense"]),
            ("03", "Préparer sa demande de mise en relation",
             ["Pour obtenir des propositions adaptées, décrivez précisément votre activité, vos sites, vos biens, vos effectifs et vos sinistres antérieurs. Signalez les activités saisonnières ou événementielles qui peuvent modifier l’exposition.",
              "Les offres disponibles et les conditions dépendent des assureurs présents sur votre territoire. Aucune proposition n’est garantie et chaque assureur décide librement des suites."],
             ["Description précise des activités", "Inventaire des biens et valeurs", "Sinistralité des dernières années", "Mesures de prévention déjà en place"]),
        ],
        checklist=[
            "Localisation et exposition du site",
            "Activités et saisonnalité",
            "Biens, stocks et équipements",
            "Sinistralité et mesures de prévention",
        ],
        faq=[
            ("Les risques cycloniques sont-ils couverts automatiquement ?",
             "Cela dépend du contrat et des garanties souscrites. Les risques naturels font souvent l’objet de conditions, de franchises ou d’extensions spécifiques."),
            ("Puis-je assurer un commerce et son stock dans un même contrat ?",
             "Une multirisque professionnelle peut regrouper locaux, stock et responsabilité civile. Le périmètre exact figure dans les conditions particulières."),
            ("Comment déclarer une activité saisonnière ?",
             "Signalez à l’assureur la nature et la période de l’activité saisonnière afin que l’exposition soit correctement évaluée."),
        ],
    ),
    # ------------------------------------------------------------------ Protection sociale collective
    "protection-personnes-collective.html": dict(
        cards_title="Situations à examiner selon votre effectif",
        cards_intro="Chaque page ci-dessous précise un aspect de la protection collective des personnes.",
        cards=[
            ("prevoyance-collective.html", "01", "Prévoyance collective"),
            ("complementaire-sante-collective.html", "02", "Complémentaire santé collective"),
            ("epargne-salariale.html", "03", "Épargne salariale"),
            ("retraite-collective.html", "04", "Retraite collective"),
            ("assurance-salaries.html", "05", "Assurance des salariés"),
            ("protection-sociale.html", "06", "Protection sociale"),
        ],
        sections=[
            ("01", "Ce que recouvre une protection collective",
             ["La protection collective regroupe les garanties mises en place au bénéfice d’un ensemble de personnes : salariés, dirigeants assimilés salariés ou catégories définies par l’entreprise. Elle comprend selon les cas la complémentaire santé, la prévoyance (arrêt de travail, invalidité, décès) et l’épargne salariale.",
              "Ces garanties s’ajoutent aux régimes obligatoires. Leur contenu, leurs plafonds et leurs conditions d’attribution sont fixés par le contrat collectif et ses avenants."],
             ["Catégories de personnes à couvrir", "Garanties obligatoires existantes", "Niveau de couverture souhaité", "Modalités d’adhésion et de sortie"]),
            ("02", "Articuler les garanties entre elles",
             ["Complémentaire santé, prévoyance et épargne salariale répondent à des besoins distincts. Vérifier les doublons et les lacunes entre contrats permet d’éviter des cotisations inutiles ou des protections insuffisantes.",
              "Les régimes obligatoires locaux ou conventionnels doivent être pris en compte : ils déterminent le périmètre réellement complémentaire des garanties souscrites."],
             ["Comparaison des niveaux de garantie", "Carences et exclusions", "Coordination avec les régimes obligatoires", "Suivi des adhésions et des ayants droit"]),
            ("03", "Mettre en place et faire vivre le dispositif",
             ["La mise en place suppose d’informer les personnes concernées, de recueillir les adhésions ou les dispenses dans les règles applicables et de déclarer les événements (arrêt de travail, invalidité, décès) dans les délais prévus.",
              "Un point annuel sur les garanties, les effectifs et les coûts permet d’ajuster le contrat aux évolutions de l’entreprise."],
             ["Information des bénéficiaires", "Bulletins d’adhésion et dispenses", "Déclarations d’événements", "Bilan annuel du dispositif"]),
        ],
        checklist=[
            "Effectif et catégories de personnel",
            "Garanties et régimes obligatoires existants",
            "Niveau de couverture et budget",
            "Documents d’adhésion et information des personnes",
        ],
        faq=[
            ("La protection collective est-elle obligatoire pour toutes les entreprises ?",
             "Les obligations varient selon l’effectif, la convention collective applicable et le territoire. Vérifiez les règles qui s’appliquent à votre situation."),
            ("Un salarié peut-il refuser d’adhérer ?",
             "Selon le dispositif et les règles applicables, des dispenses d’adhésion sont possibles dans certains cas. Vérifiez les conditions prévues par le contrat et les textes applicables."),
            ("Que se passe-t-il au départ d’un salarié ?",
             "Les conditions de maintien ou de cessation des garanties sont prévues par le contrat et les textes applicables. Vérifiez les modalités de portabilité ou de continuité."),
        ],
    ),
    # ------------------------------------------------------------------ Dirigeants
    "responsabilite-dirigeant.html": dict(
        cards_title="Situations à examiner selon votre statut",
        cards_intro="Chaque page ci-dessous précise un aspect de la responsabilité des dirigeants.",
        cards=[
            ("rc-dirigeants.html", "01", "RC des dirigeants"),
            ("assurance-dirigeant.html", "02", "Protection sociale du dirigeant"),
            ("responsabilite-civile-professionnelle.html", "03", "Responsabilité civile professionnelle"),
            ("assurance-entreprise.html", "04", "Assurances pour les entreprises"),
            ("eti-grandes-entreprises.html", "05", "ETI et grandes entreprises"),
            ("gestion-patrimoine-dirigeants.html", "06", "Gestion de patrimoine des dirigeants"),
        ],
        sections=[
            ("01", "Ce que recouvre la responsabilité du dirigeant",
             ["Un dirigeant peut voir sa responsabilité engagée à plusieurs titres : fautes de gestion vis-à-vis de la société ou des associés, manquements vis-à-vis des tiers, obligations propres à une activité réglementée ou à la qualité d’employeur.",
              "Les régimes de responsabilité diffèrent selon la forme juridique, la qualité du dirigeant (de droit ou de fait) et la nature du manquement. Les sanctions peuvent être civiles, administratives ou pénales."],
             ["Forme juridique et statut du dirigeant", "Délégations et répartition des pouvoirs", "Obligations réglementaires propres à l’activité", "Litiges ou mises en cause antérieurs"]),
            ("02", "Les garanties qui peuvent intervenir",
             ["Une assurance responsabilité civile des dirigeants vise à couvrir certains dommages résultant de fautes de gestion, dans les conditions et limites du contrat. Elle ne couvre pas les amendes ni les fautes intentionnelles ou personnelles exclues.",
              "Elle se distingue de la responsabilité civile professionnelle de l’entreprise, qui couvre les dommages causés aux tiers du fait de l’activité, et de la protection sociale du dirigeant, qui porte sur la santé, la prévoyance et la retraite."],
             ["Périmètre exact de la garantie", "Plafonds et franchises", "Exclusions (faute intentionnelle, amendes)", "Défense et frais de procédure"]),
            ("03", "Prévenir et documenter",
             ["Une gouvernance documentée — procès-verbaux, délégations écrites, suivi des obligations réglementaires — réduit le risque de mise en cause personnelle. Conserver ces éléments facilite aussi le traitement d’un éventuel litige.",
              "Vérifiez les déclarations faites à l’assureur et signalez les changements de fonction, de périmètre ou de structure susceptibles d’affecter le contrat."],
             ["Procès-verbaux et décisions documentées", "Délégations de pouvoirs écrites", "Suivi des obligations réglementaires", "Déclarations et mises à jour du contrat"]),
        ],
        checklist=[
            "Statut et fonctions du dirigeant",
            "Délégations et organisation des pouvoirs",
            "Obligations réglementaires de l’activité",
            "Litiges et mises en cause antérieurs",
        ],
        faq=[
            ("La responsabilité du dirigeant est-elle couverte par l’assurance de l’entreprise ?",
             "Pas automatiquement : la responsabilité civile de l’entreprise et celle des dirigeants sont généralement distinctes. Vérifiez les contrats en place et les personnes assurées."),
            ("Quelles fautes sont exclues ?",
             "Les fautes intentionnelles et personnelles, les amendes et certaines sanctions sont en principe exclues. Le détail figure dans les conditions générales et particulières."),
            ("Que couvre la défense pénale ou disciplinaire ?",
             "Certains contrats prévoient une garantie de défense avec un plafond et des conditions propres. Vérifiez ce point dans le contrat."),
        ],
    ),
    "risques-climatiques-outre-mer.html": dict(
        cards_title="Situations à examiner selon votre territoire",
        cards_intro="Chaque page ci-dessous précise un aspect de la prévention et de la couverture des risques naturels.",
        cards=[
            ("outre-mer.html", "01", "Assurances en Outre-mer"),
            ("assurance-outre-mer-territoires.html", "02", "Protéger une entreprise en Outre-mer"),
            ("sante-prevoyance-outre-mer.html", "03", "Santé et prévoyance en Outre-mer"),
            ("assurance-multirisque-professionnelle.html", "04", "Assurance multirisque professionnelle"),
            ("prevention-risques.html", "05", "Prévention des risques professionnels"),
            ("locaux-biens-professionnels.html", "06", "Locaux et biens professionnels"),
        ],
        sections=[
            ("01", "Les aléas à prendre en compte",
             ["Selon les territoires d’Outre-mer, l’exposition aux aléas climatiques et naturels varie : cyclones et vents violents, fortes pluies et inondations, séismes, mouvements de terrain ou sargasses. Chaque aléa produit des dommages différents sur les bâtiments, les équipements et les stocks.",
              "La localisation exacte, le type de construction, la présence de protections et la topographie du site influencent l’évaluation du risque."],
             ["Historique des événements sur le site", "Type de construction et toiture", "Exposition des stocks et des équipements", "Mesures de protection déjà installées"]),
            ("02", "Prévenir les dommages",
             ["Des mesures de prévention simples limitent les pertes : arrimage des équipements, protection des ouvertures, surélévation des stocks, entretien des toitures et des évacuations d’eau, plan de mise à l’abri avant un événement annoncé.",
              "Certains assureurs accordent des conditions particulières en fonction des mesures de prévention en place. Conservez les justificatifs (factures, photos, attestations d’intervention)."],
             ["Mesures de protection du bâtiment", "Plan de mise à l’abri", "Entretien et vérifications périodiques", "Documents et preuves conservés"]),
            ("03", "Assurer et déclarer un sinistre",
             ["Les garanties relatives aux risques naturels font souvent l’objet de conditions, de plafonds et de franchises propres. Il est important de vérifier si l’aléa est couvert, à quel niveau et sous quelles conditions.",
              "En cas de sinistre, déclarez rapidement en conservant les preuves (photos, inventaires, factures). Les délais et les justificatifs figurent dans les conditions du contrat."],
             ["Vérification des aléas couverts", "Franchises et plafonds applicables", "Procédure de déclaration", "Documents et preuves à conserver"]),
        ],
        checklist=[
            "Localisation exacte et aléas concernés",
            "État du bâtiment et protections existantes",
            "Valeur des biens et des stocks",
            "Mesures de prévention et justificatifs",
        ],
        faq=[
            ("Les risques cycloniques sont-ils couverts automatiquement par une multirisque ?",
             "Les garanties relatives aux risques naturels varient selon le contrat : elles peuvent faire l’objet d’une extension, de conditions ou de franchises spécifiques. Vérifiez les conditions applicables."),
            ("La perte d’exploitation consécutive à un événement climatique est-elle couverte ?",
             "La perte d’exploitation est une garantie distincte ou optionnelle, avec des conditions propres de délai et de calcul. Vérifiez le contrat."),
            ("Que faire avant un événement annoncé ?",
             "Mettez en œuvre votre plan de mise à l’abri, protégez les équipements et les documents, et suivez les consignes des autorités locales."),
        ],
    ),
    "responsabilite-environnementale.html": dict(
        cards_title="Situations à examiner selon votre activité",
        cards_intro="Chaque page ci-dessous précise un aspect de la prévention et de la couverture des dommages environnementaux.",
        cards=[
            ("responsabilite-civile-professionnelle.html", "01", "Responsabilité civile professionnelle"),
            ("assurance-multirisque-professionnelle.html", "02", "Assurance multirisque professionnelle"),
            ("prevention-risques.html", "03", "Prévention des risques professionnels"),
            ("protection-activite.html", "04", "Protection de l’activité"),
            ("construction.html", "05", "Assurance construction"),
            ("decennale.html", "06", "Assurance décennale"),
        ],
        sections=[
            ("01", "Ce que recouvre le risque environnemental",
             ["Le risque environnemental correspond aux dommages causés à l’environnement ou aux tiers du fait de l’activité : pollution des sols ou de l’eau, rejets accidentels, incendie de stockages, nuisances ou atteintes à la biodiversité.",
              "Ses conséquences peuvent être durables et coûteuses : dépollution, mesures de remise en état, frais d’expertise, préjudice d’image et obligations réglementaires."],
             ["Activités et produits manipulés", "Stockages et réseaux (cuves, canalisations)", "Sensibilité du voisinage et du milieu", "Obligations réglementaires propres au site"]),
            ("02", "Prévenir et encadrer les risques",
             ["La prévention passe par des stockages adaptés, des rétentions, des procédures d’urgence et un entretien des équipements. Un plan de lutte contre les pollutions et la formation des équipes réduisent la probabilité et l’ampleur d’un événement.",
              "Les assureurs peuvent demander des mesures de prévention ou appliquer des conditions particulières en fonction de l’activité exercée et de la nature des produits utilisés."],
             ["Stockages et rétentions", "Procédures d’urgence et plan de crise", "Entretien des équipements et des réseaux", "Formation du personnel"]),
            ("03", "Articuler les garanties et anticiper",
             ["Une assurance responsabilité environnementale complète, selon le contrat, les garanties de responsabilité civile et de dommages aux biens. Vérifiez les plafonds, les franchises et les exclusions, notamment les dommages progressifs ou connus avant souscription.",
              "En cas d’incident, déclarez rapidement, limitez l’extension de la pollution et documentez les mesures prises. Ces éléments facilitent le traitement du dossier et l’indemnisation."],
             ["Périmètre de la garantie environnement", "Cumul avec la responsabilité civile et la multirisque", "Exclusions et franchises", "Procédure de déclaration d’incident"]),
        ],
        checklist=[
            "Activités et produits susceptibles de polluer",
            "État des stockages et des réseaux",
            "Mesures de prévention et de rétention",
            "Contrats d’assurance existants",
        ],
        faq=[
            ("La responsabilité civile professionnelle couvre-t-elle les pollutions ?",
             "Les garanties de responsabilité civile excluent souvent certains dommages environnementaux ou prévoient des conditions spécifiques. Vérifiez les clauses applicables."),
            ("Une assurance environnement est-elle obligatoire ?",
             "Les obligations varient selon l’activité et les réglementations applicables. Des garanties peuvent également être exigées par des donneurs d’ordre ou dans le cadre d’installations classées."),
            ("Que faire en cas de pollution détectée ?",
             "Limitez l’extension de la pollution, informez votre assureur dans les délais prévus et conservez les éléments de preuve et les factures d’intervention."),
        ],
    ),
    # ------------------------------------------------------------------ Métiers et profils
    "assurance-acteurs-sport.html": dict(
        cards_title="Protéger l’association ou le club et ses activités",
        cards_intro="Selon l’objet et les activités, les protections utiles diffèrent.",
        cards=[
            ("assurance-associations.html", "01", "Assurance pour les associations"),
            ("responsabilite-civile-professionnelle.html", "02", "Responsabilité civile professionnelle"),
            ("protection-juridique.html", "03", "Protection juridique professionnelle"),
            ("locaux-biens-professionnels.html", "04", "Locaux et biens professionnels"),
            ("assurance-salaries.html", "05", "Assurance des salariés"),
            ("assurances-obligatoires.html", "06", "Assurances obligatoires selon le métier"),
        ],
        sections=[
            ("01", "Les risques propres aux activités sportives",
             ["Clubs, associations, fédérations, organisateurs et professionnels du sport exposent des personnes variées : pratiquants, bénévoles, encadrants, salariés et spectateurs. Les risques portent sur les dommages corporels, la responsabilité vis-à-vis des participants, les dommages aux équipements et l’annulation d’événements.",
              "Le périmètre des garanties dépend des disciplines, des lieux de pratique, des publics accueillis et des événements organisés. Les activités déclarées doivent correspondre à la réalité."],
             ["Disciplines et lieux de pratique", "Public accueilli et mineurs", "Encadrants, bénévoles et salariés", "Événements et manifestations organisés"]),
            ("02", "Garanties à examiner",
             ["Une responsabilité civile de l’organisateur couvre les dommages causés aux tiers dans le cadre des activités. Des garanties accidents ou individelles peuvent compléter la protection des pratiquants et des bénévoles selon les conditions du contrat.",
              "Les biens (équipements, locaux, matériel) et l’annulation d’événements relèvent de garanties distinctes. Vérifiez ce qui est couvert par vos contrats actuels et ce qui nécessite une extension."],
             ["Responsabilité civile de l’organisateur", "Garanties accidents des pratiquants", "Biens et équipements", "Annulation d’événement"]),
            ("03", "Préparer sa demande de mise en relation",
             ["Décrivez précisément votre structure, vos disciplines, vos lieux de pratique, vos effectifs et vos événements. Signalez les activités nouvelles ou saisonnières susceptibles de modifier l’exposition.",
              "Les offres disponibles et les conditions dépendent des assureurs. Aucune proposition n’est garantie et chaque assureur décide librement des suites."],
             ["Description des activités et des publics", "Inventaire des équipements et locaux", "Sinistralité et déclarations antérieures", "Mesures de prévention et d’encadrement"]),
        ],
        checklist=[
            "Disciplines et activités déclarées",
            "Public accueilli et mineurs",
            "Événements et manifestations",
            "Bénévoles, encadrants et salariés",
        ],
        faq=[
            ("Les bénévoles sont-ils couverts ?",
             "La couverture dépend du contrat et de la nature de l’activité. Vérifiez les garanties de responsabilité civile et les garanties accidents prévues."),
            ("Faut-il une assurance spécifique pour organiser un événement ?",
             "C’est fortement recommandé et parfois exigé par le lieu d’accueil ou les partenaires. Signalez l’événement à votre assureur si le contrat le prévoit."),
            ("Une association sportive doit-elle assurer ses pratiquants ?",
             "Selon les disciplines et les réglementations applicables, des garanties peuvent être exigées. Vérifiez les obligations propres à votre fédération ou à votre activité."),
        ],
    ),
    "assurance-startups.html": dict(
        cards_title="Situations à examiner selon le stade de développement",
        cards_intro="Chaque page ci-dessous précise un aspect de la protection d’une jeune entreprise.",
        cards=[
            ("cyber-risques-professionnels.html", "01", "Cyber risques professionnels"),
            ("responsabilite-civile-professionnelle.html", "02", "Responsabilité civile professionnelle"),
            ("assurance-entreprise.html", "03", "Assurances pour les entreprises"),
            ("creation-entreprise.html", "04", "Créateurs d’entreprise"),
            ("assurance-salaries.html", "05", "Assurance des salariés"),
            ("protection-juridique.html", "06", "Protection juridique professionnelle"),
        ],
        sections=[
            ("01", "Les risques qui évoluent avec l’entreprise",
             ["Une start-up connaît des étapes successives : création, premiers clients, levée de fonds, recrutements, internationalisation. À chaque étape, l’exposition évolue : responsabilité liée au produit ou au service, protection des données, locaux et équipements, protection des associés et des salariés.",
              "Les contrats d’assurance doivent être revus à chaque changement significatif : nouvelle activité, nouveau site, nouvel effectif ou nouvelle technologie."],
             ["Activité et produit ou service proposés", "Données clients et systèmes informatiques", "Équipe et statut des personnes", "Locaux et équipements"]),
            ("02", "Construire un socle de garanties",
             ["Un socle minimal comprend généralement une responsabilité civile professionnelle couvrant l’activité déclarée, une protection des locaux et du matériel et, selon le secteur, une garantie cyber ou une garantie spécifique au produit.",
              "Les associés et dirigeants peuvent examiner une garantie prévoyance ou de protection du dirigeant. Les salariés relèvent, eux, d’une complémentaire santé et d’une prévoyance collective selon les règles applicables."],
             ["Responsabilité civile professionnelle", "Locaux, matériel et perte d’exploitation", "Cyber risques et données", "Prévoyance des dirigeants et des salariés"]),
            ("03", "Préparer sa demande de mise en relation",
             ["Un dossier clair — présentation de l’entreprise, chiffre d’affaires prévisionnel, nature des clients et des prestations, sinistralité éventuelle — facilite l’analyse des assureurs.",
              "Les offres disponibles et les conditions dépendent des assureurs et du stade de l’entreprise. Aucune proposition n’est garantie et chaque assureur décide librement des suites."],
             ["Présentation de l’activité et du modèle", "Chiffre d’affaires et prévisions", "Sécurité des données et des systèmes", "Besoins prioritaires par étape"]),
        ],
        checklist=[
            "Activité, produit et clients visés",
            "Équipe, associés et salariés",
            "Locaux, matériel et données",
            "Garanties déjà souscrites et échéances",
        ],
        faq=[
            ("Faut-il une assurance dès la création ?",
             "Selon l’activité, certaines assurances sont obligatoires et d’autres fortement recommandées. Il est utile d’identifier rapidement les risques prioritaires et les garanties correspondantes."),
            ("Quelle assurance pour une activité numérique ?",
             "La responsabilité civile professionnelle et la couverture des cyber risques sont généralement examinées ensemble, au regard des données traitées et des engagements clients."),
            ("Comment assurer les associés et les dirigeants ?",
             "La protection sociale du dirigeant (santé, prévoyance, retraite) et sa responsabilité peuvent être couvertes par des garanties adaptées. Vérifiez les contrats en place."),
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
        s = s[:anchor] + build_block(cfg) + "\n" + s[anchor:]
        open(path, "w", encoding="utf-8", newline="\n").write(s)
        changed += 1
        print("enrichi:", file)
    print(f"{changed} page(s) enrichie(s).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
