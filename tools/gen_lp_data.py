#!/usr/bin/env python3
"""Fiches des 4 LP SEA existantes fournies (vérifiées le 14/12/2026).

Sources publiques consultées (lecture seule, aucune modification) :
  - https://www.comparateurpro.fr/assurance-tns-pro-v2-adw
  - https://www.comparateurpro.fr/protection-sociale-collective/
  - https://www.comparateurpro.fr/assurance-consultant-societe-conseil-v2/
  - https://www.comparateurpro.fr/assurance/agriculteur

D2 : aucune LP n'est raccordée au mini-site et aucune URL de campagne n'est
modifiée, redirigée ou copiée dans `site-assurances_02/`. Les faits ci-dessous
sont repris tels quels des pages publiques ; les éléments non vérifiables
(backend, routage CRM, rémunération) restent marqués « À VALIDER ».
"""

LP_SEA = [
    dict(
        ligne=30,
        libelle="Loi Madelin – protection sociale des TNS",
        url="https://www.comparateurpro.fr/assurance-tns-pro-v2-adw",
        parametres_exemple="?ltm_source=ADW&ltm_category=462&ltm_typ=typ-categories",
        page_mini_site=("loi-madelin.html", "loi-madelin.html"),
        titre="Assurance TNS Pro V2 - ADW",
        entete="Logo ComparateurPro · lien « Vous êtes assureur ? » vers hellolead.pro/contact/?ltm_source=ADW_tns",
        promesse="« Trouvez le meilleur prix pour votre protection sociale individuelle ! » — « économisez jusqu’à 35 % » (allégation marketing de la page, non garantie)",
        formulaire=[
            "Multi-étapes (9 écrans) : type de contrat (complémentaire santé / prévoyance / épargne-retraite individuelle) ; régime actuel (TNS, salarié, MSA, autre) ; auto/micro-entrepreneur ; nombre de salariés à assurer ; assurances professionnelles complémentaires (RCP, multirisque, décennale, marchandises, véhicules) et nombre de véhicules ; assureur actuel (Allianz, Axa, Gan/Groupama, April, Generali, aucun) ; e-mail de réception des devis ; société concernée ; société existante ou en création ; nom du destinataire ; téléphone mobile.",
            "Vérification SMS : code à 6 chiffres, valable 10 minutes, à usage unique (boutons « Recevoir le code » / « Vérifier »).",
            "Consentement : question « J’accepte / Je n’accepte pas » — message d’erreur « Vous devez accepter les termes et conditions. »",
            "Écran de succès : « Merci ! Votre demande a bien été reçue ! »",
        ],
        visuels="Logos partenaires affichés : Allianz, AXA, Generali, Groupama, Hiscox, MACIF, MMA, Mercer, Garance (affichage décoratif, sans preuve de partenariat contractuel vérifiée ici).",
        contenu_long="Article éditorial « Assurance Santé Professionnelle : Protégez Votre Santé et la Pérennité de Votre Activité » (avantages, optimisation fiscale), bloc « Exprimez votre besoin / Un conseiller vous contacte / Recevez des offres adaptées ».",
        tracking="Paramètres ltm_source / ltm_category / ltm_typ transmis dans les liens de la page (ex. lien « assureur ») et conservés dans l’URL de campagne. Implémentation analytics de la LP (GTM/consentement) : À VALIDER.",
        ecarts=["La page promet « jusqu’à 35 % » d’économies : aucune reprise de cette allégation dans le mini-site (règle « ne rien inventer / ne pas promettre »).",
                "La LP s’adresse à la protection sociale individuelle TNS ; la page cible du mini-site (`loi-madelin.html`) traite le cadre fiscal et social de la loi Madelin : complémentaires, pas équivalentes."],
        recommandation="Conserver la LP telle quelle pour les campagnes (D2) ; ne pas la rediriger. Si l’indexation est souhaitée (D5), vérifier d’abord le contenu, le consentement et la mention des destinataires.",
        a_valider=["Backend du formulaire et endpoint réel de transmission (À VALIDER — non visible côté public)",
                   "Routage CRM et identifiant de formulaire (À VALIDER)",
                   "Présence d’un bandeau cookies / GTM et base légale analytics sur la LP (À VALIDER)",
                   "Véracité des logos partenaires et des allégations « jusqu’à 35 % » (validation éditeur)",
                   "Règle d’indexation D5 : indexable ou noindex"],
    ),
    dict(
        ligne=34,
        libelle="Protection sociale collective",
        url="https://www.comparateurpro.fr/protection-sociale-collective/",
        parametres_exemple="?ltm_source=ADW&ltm_category=462&ltm_typ=typ-categories",
        page_mini_site=("protection-sociale-collective.html", "protection-sociale.html"),
        titre="Protection sociale collective – Mutuelle, Prévoyance & Retraite complémentaire | ComparateurPro",
        entete="Logo ComparateurPro · lien « Vous êtes assureur ? » vers hellolead.pro/contact/?ltm_source=ADW_protection_sociale_collective",
        promesse="« Protégez vos salariés. Optimisez vos contrats de protection sociale collective. » — chiffres affichés : « +40 compagnies partenaires », « 48h délai moyen de retour », « 0€ service sans engagement » (allégations de la page)",
        formulaire=[
            "Multi-étapes : contrat à comparer (complémentaire santé collective, prévoyance collective, retraite complémentaire) ; nombre de salariés à assurer ; assureur actuel (Allianz, Axa, Gan/Groupama, April, Generali, aucun) ; e-mail de réception des devis ; société concernée ; société existante ou en création ; nom du destinataire ; téléphone mobile.",
            "Vérification SMS : code à 6 chiffres, valable 10 minutes, à usage unique.",
            "Consentement : « J’accepte / Je n’accepte pas » — blocage si non accepté.",
            "Écran de succès : « Merci ! Votre demande a bien été reçue ! »",
        ],
        visuels="Logos partenaires affichés (Allianz, AXA, Generali, Groupama, Hiscox, MACIF, MMA, Mercer, Garance).",
        contenu_long="Parcours en 3 étapes (décrire ses besoins, échanger avec un conseiller, comparer et choisir), tableau comparatif « Sans comparaison / Avec ComparateurPro », trois familles de solutions (mutuelle collective, prévoyance collective, retraite complémentaire : PERO, PERCOL, épargne salariale).",
        tracking="Paramètres ltm_* présents dans les liens (lien assureur). Implémentation analytics et consentement de la LP : À VALIDER.",
        ecarts=["La LP couvre aussi la retraite complémentaire collective et l’épargne salariale, traitées par des pages distinctes du mini-site (`retraite-collective.html`, `epargne-salariale.html`).",
                "La page cible `protection-sociale-collective.html` du mini-site n’a pas de formulaire de lead propre (page d’information) ; la LP, elle, collecte des demandes."],
        recommandation="Conserver la LP pour les campagnes. Envisager, si D5 le permet, un lien depuis la page du mini-site vers la LP pour les visiteurs prêts à demander un devis (sans modifier l’URL de campagne).",
        a_valider=["Backend du formulaire et endpoint réel de transmission (À VALIDER — non visible côté public)",
                   "Routage CRM et identifiant de formulaire (À VALIDER)",
                   "Vérification des chiffres affichés (+40 compagnies, 48h, 0 €) par l’éditeur",
                   "Règle d’indexation D5 : indexable ou noindex"],
    ),
    dict(
        ligne=60,
        libelle="Consultant",
        url="https://www.comparateurpro.fr/assurance-consultant-societe-conseil-v2/",
        parametres_exemple="?ltm_source=ADW&ltm_category=462&ltm_typ=typ-categories",
        page_mini_site=("consultant.html", "consultant.html"),
        titre="Assurances professionnelles pour consultants et sociétés de conseil | Comparateurpro",
        entete="Encart « Consultants & sociétés de conseil » · pas de lien assureur visible dans le contenu extrait",
        promesse="« Trouvez le meilleur prix pour votre protection professionnelle ! » — « économisez jusqu’à 35 % » (allégation marketing de la page)",
        formulaire=[
            "Formulaire en 7 étapes (« Étape 1 sur 7 ») : types d’assurances professionnelles (RC pro, multirisque, protections personnelles individuelle ou collective) ; garanties recherchées (cyber, matériel informatique, perte d’exploitation, vol, incendie/dégâts des eaux, RCE, protection juridique, autre) ; type de protection sociale ; effectif (0-1 à plus de 50) ; statut du dirigeant (salarié ou TNS) ; auto-entrepreneur oui/non ; société existante ou en création ; coordonnées (prénom, nom, e-mail professionnel, société, code postal, mobile).",
            "Vérification SMS : code à 6 chiffres, valable 10 minutes, à usage unique.",
            "Consentement : « J’accepte / Je n’accepte pas ».",
            "Écran de succès : « Merci, votre demande a bien été reçue — Vous recevrez prochainement un SMS vous précisant quelles compagnies d’assurance prendront contact avec vous. »",
        ],
        visuels="Bandeau « Des assureurs partenaires reconnus » avec logos Allianz, AXA, Generali, Groupama, Hiscox, MACIF, Mercer, MMA.",
        contenu_long="Sections RC pro et multirisque, « Pourquoi est-elle indispensable ? », astuce télétravail/coworking, protections personnelles (santé, prévoyance, retraite individuelle PER), parcours en 3 étapes.",
        tracking="Paramètres ltm_* conservés dans l’URL ; aucun lien de tracking interne visible dans le contenu extrait. Implémentation analytics : À VALIDER.",
        ecarts=["La LP collecte aussi des demandes de protection sociale individuelle et collective, alors que la page cible `consultant.html` du mini-site est centrée RC pro / multirisque.",
                "La LP promet une économie « jusqu’à 35 % » : non reprise sur le mini-site."],
        recommandation="Conserver la LP pour les campagnes. La page `consultant.html` peut renvoyer vers elle pour la demande de devis, sans modifier l’URL de campagne ni dupliquer le formulaire.",
        a_valider=["Backend du formulaire et endpoint réel de transmission (À VALIDER — non visible côté public)",
                   "Routage CRM et identifiant de formulaire (À VALIDER)",
                   "Présence d’un bandeau cookies / GTM sur la LP (À VALIDER)",
                   "Règle d’indexation D5 : indexable ou noindex"],
    ),
    dict(
        ligne=71,
        libelle="Agriculture",
        url="https://www.comparateurpro.fr/assurance/agriculteur",
        parametres_exemple="?ltm_source=ADW&ltm_category=462&ltm_typ=typ-categories",
        page_mini_site=("agriculture.html", "agriculture.html"),
        titre="Assurance Agriculteur",
        entete="Logo ComparateurPro · lien « Vous êtes assureur ? » vers hellolead.pro/contact?ltm_source=ADW_agriculteur",
        promesse="« Choisissez votre solution personnalisée en quelques clics, et économisez jusqu’à 35 % sur vos contrats d’assurances » (allégation marketing de la page)",
        formulaire=[
            "Multi-étapes : contrats souhaités (multirisque exploitation agricole, récoltes/élevage, flotte agricole, RC professionnelle et vie privée, santé/épargne/retraite exploitant) ; effectif (0 à 1 … 100 et plus) ; auto-entrepreneur oui/non ; e-mail de réception des devis ; société concernée ; société existante ou en création ; nom du destinataire ; téléphone mobile.",
            "Vérification SMS : code à 6 chiffres, valable 10 minutes, à usage unique.",
            "Consentement : « J’accepte / Je n’accepte pas ».",
            "Écran de succès : « Merci ! Votre demande a bien été reçue ! »",
        ],
        visuels="Logos partenaires affichés (Allianz, AXA, Generali, Groupama, Hiscox, MACIF, MMA, Mercer, Garance).",
        contenu_long="Article « Protégez votre exploitation agricole avec une assurance complète et adaptée » : multirisque exploitation agricole, récoltes, élevage, flotte agricole, RC professionnelle et vie privée, perte d’exploitation, protection juridique, santé/épargne/retraite.",
        tracking="Paramètres ltm_* dans le lien assureur (ADW_agriculteur). Implémentation analytics : À VALIDER.",
        ecarts=["La LP mentionne une « conformité réglementaire, notamment sur la responsabilité civile obligatoire » : formulation optimiste non reprise telle quelle dans le mini-site (la page `agriculture.html` reste prudente sur les obligations)."],
        recommandation="Conserver la LP pour les campagnes. La page `agriculture.html` peut pointer vers elle pour la demande de devis sans modifier l’URL de campagne.",
        a_valider=["Backend du formulaire et endpoint réel de transmission (À VALIDER — non visible côté public)",
                   "Routage CRM et identifiant de formulaire (À VALIDER)",
                   "Base réglementaire exacte de l’obligation de RC invoquée par la LP (validation juridique)",
                   "Règle d’indexation D5 : indexable ou noindex"],
    ),
]
