#!/usr/bin/env python3
"""Composants communs du mini-site Comparateur Pro (stdlib uniquement).

Fournit :
  - la navigation cible (5 rubriques) et le pied de page unifié ;
  - la construction des balises <head> (title, description, canonical, robots, OG, JSON-LD) ;
  - les gabarits de pages (hub, offre, métier, intention, guide, conversion, information) ;
  - l'échappement HTML.
"""
import html
import json

SITE_ORIGIN = "https://www.comparateurpro.fr/site-assurances/"

def e(value):
    return html.escape(str(value), quote=True)

# ---------------------------------------------------------------------------
# Navigation cible : 5 rubriques (Feuille 1 + Benchmark et recommandations)
# Chaque panneau est une grille de colonnes ; tous les liens internes existants
# et nouveaux restent accessibles (aucune page orpheline).
# ---------------------------------------------------------------------------
NAV = [
    {
        "id": "assurances-menu",
        "button": "Assurances à comparer",
        "cls": "activity-toggle",
        "cols": [
            ("Activité professionnelle", "protection-activite.html", [
                ("Assurance multirisque professionnelle", "assurance-multirisque-professionnelle.html"),
                ("Locaux et biens professionnels", "locaux-biens-professionnels.html"),
                ("Véhicule professionnel et flotte", "vehicules-professionnels-flotte.html"),
                ("Responsabilité civile professionnelle", "responsabilite-civile-professionnelle.html"),
                ("Assurance construction", "construction.html"),
                ("Assurance décennale", "decennale.html"),
                ("Cyber risques", "cyber-risques-professionnels.html"),
                ("Protection juridique professionnelle", "protection-juridique.html"),
                ("Responsabilité environnementale", "responsabilite-environnementale.html"),
                ("Local commercial", "local-commercial.html"),
                ("Entrepôt", "entrepot.html"),
                ("Bureaux", "bureaux.html"),
                ("Usine et locaux industriels", "usine-locaux-industriels.html"),
                ("Propriétaire non occupant (PNO)", "pno-professionnel.html"),
                ("Perte d’exploitation", "perte-exploitation.html"),
                ("Matériel et marchandises", "materiel-marchandises.html"),
                ("RC exploitation", "rc-exploitation.html"),
                ("RC des dirigeants", "rc-dirigeants.html"),
                ("RC médicale", "rc-medicale.html"),
                ("Tous risques chantier", "tous-risques-chantier.html"),
                ("Dommages-ouvrage", "dommages-ouvrage.html"),
                ("Auto et utilitaire professionnel", "auto-utilitaire.html"),
                ("Flotte automobile", "flotte-automobile.html"),
                ("Marchandises transportées", "marchandises-transportees.html"),
            ]),
            ("Protection sociale", "protection-sociale.html", [
                ("Protection sociale TNS", "protection-sociale-tns.html"),
                ("Loi Madelin : conditions et repères", "loi-madelin.html"),
                ("Mutuelle TNS (complémentaire santé)", "complementaire-sante-dirigeant.html"),
                ("Prévoyance TNS", "prevoyance-dirigeant.html"),
                ("Maintien des revenus en cas d’arrêt", "maintien-revenus-independant.html"),
                ("Protection sociale du dirigeant", "assurance-dirigeant.html"),
                ("Assurance des salariés", "assurance-salaries.html"),
                ("Complémentaire santé collective", "complementaire-sante-collective.html"),
                ("Prévoyance collective", "prevoyance-collective.html"),
            ]),
            ("Épargne, retraite et patrimoine", "epargne-retraite.html", [
                ("Retraite des indépendants et PER", "retraite-dirigeant.html"),
                ("Retraite individuelle (PER individuel)", "per-individuel.html"),
                ("Gestion de patrimoine des dirigeants", "gestion-patrimoine-dirigeants.html"),
                ("Épargne salariale", "epargne-salariale.html"),
                ("Retraite collective", "retraite-collective.html"),
                ("Responsabilité du dirigeant", "responsabilite-dirigeant.html"),
            ]),
            ("Autres univers", None, [
                ("Assurance-crédit", "assurance-credit.html"),
                ("Assurances en Outre-mer", "outre-mer.html"),
                ("Cautions et garanties professionnelles", "cautions-garanties-professionnelles.html"),
                ("Fraude et cyberfraude", "fraude-cyberfraude-entreprise.html"),
                ("Protection des personnes salariées ou non", "protection-personnes-collective.html"),
            ]),
        ],
    },
    {
        "id": "metiers-menu",
        "button": "Votre métier",
        "cls": "section-toggle",
        "cols": [
            ("Secteurs", "assurance-professionnels.html", [
                ("Bâtiment et travaux publics", "btp.html"),
                ("Commerce de proximité", "commerces.html"),
                ("Hôtellerie et restauration", "hotellerie-restauration.html"),
                ("Industrie", "industrie.html"),
                ("Services, conseil et numérique", "services-conseil.html"),
                ("Agriculture", "agriculture.html"),
                ("Associations", "assurance-associations.html"),
                ("Franchises et réseaux", "assurance-franchises.html"),
                ("Acteurs du sport", "assurance-acteurs-sport.html"),
            ]),
            ("Métiers et professions", "assurance-profession-liberale.html", [
                ("Consultant / société de conseil", "consultant.html"),
                ("Professions libérales et indépendants", "assurance-profession-liberale.html"),
                ("Infirmier libéral", "assurance-infirmier-liberal.html"),
                ("Notaire libéral", "assurance-notaire-liberal.html"),
                ("Artisan indépendant", "assurance-artisan-independant.html"),
            ]),
            ("Métiers et secteurs spécialisés", "assurance-professionnels.html", [
                ("Plombier-chauffagiste", "plombier.html"),
                ("Électricien", "electricien.html"),
                ("Maçon", "macon.html"),
                ("Peintre en bâtiment", "peintre.html"),
                ("Boulangerie-pâtisserie", "boulangerie.html"),
                ("Commerce alimentaire", "commerce-alimentaire.html"),
                ("Commerce de gros", "commerce-de-gros.html"),
                ("Restaurant", "restaurant.html"),
                ("Hôtel", "hotel.html"),
                ("Coiffure et esthétique", "coiffure-esthetique.html"),
                ("Freelance informatique", "freelance-informatique.html"),
                ("Agence de communication", "agence-communication.html"),
                ("Immobilier", "immobilier.html"),
                ("Syndics et gestionnaires", "syndics-gestionnaires.html"),
                ("Transport et logistique", "transport-logistique.html"),
                ("Taxi et VTC", "taxi-vtc.html"),
                ("Garages et automobile", "garages-automobile.html"),
                ("E-commerce", "e-commerce.html"),
                ("Nettoyage", "nettoyage.html"),
                ("Sécurité privée", "securite.html"),
                ("Formation", "formation.html"),
            ]),
        ],
    },
    {
        "id": "entreprise-menu",
        "button": "Votre entreprise",
        "cls": "section-toggle",
        "cols": [
            ("Par profil", "assurance-entreprise.html", [
                ("Micro-entrepreneurs et freelances", "micro-entrepreneurs.html"),
                ("Créateurs d’entreprise", "creation-entreprise.html"),
                ("TPE et PME", "tpe-pme.html"),
                ("ETI et grandes entreprises", "eti-grandes-entreprises.html"),
                ("Start-ups", "assurance-startups.html"),
            ]),
            ("Vos risques", "protection-activite.html", [
                ("Protection de l’activité", "protection-activite.html"),
                ("Multirisque professionnelle", "assurance-multirisque-professionnelle.html"),
                ("Cyber risques", "cyber-risques-professionnels.html"),
                ("Protéger mes salariés", "assurance-salaries.html"),
            ]),
        ],
    },
    {
        "id": "besoins-menu",
        "button": "Votre besoin",
        "cls": "section-toggle",
        "cols": [
            ("Parcours", "besoins.html", [
                ("Changer d’assurance professionnelle", "changer-assurance-professionnelle.html"),
                ("Renouveler mon assurance professionnelle", "renouvellement-assurance-professionnelle.html"),
                ("Après une résiliation", "assurance-apres-resiliation.html"),
                ("Assurer plusieurs établissements", "assurance-multi-etablissements.html"),
                ("Diagnostic des besoins", "diagnostic-assurances.html"),
            ]),
            ("Devis et mise en relation", "contact.html", [
                ("Demander des devis", "devis.html"),
                ("Être rappelé", "rappel.html"),
                ("Être mis en relation", "contact.html"),
            ]),
        ],
    },
    {
        "id": "conseils-menu",
        "button": "Conseils",
        "cls": "section-toggle",
        "cols": [
            ("Guides", "comparatifs.html", [
                ("Préparer une demande d’assurance", "comparatifs.html"),
                ("Assurances obligatoires", "assurances-obligatoires.html"),
                ("Combien coûte une assurance pro ?", "prix-assurance-pro.html"),
                ("RC pro ou multirisque ?", "rc-pro-ou-multirisque.html"),
                ("FAQ assurance professionnelle", "faq.html"),
                ("Glossaire de l’assurance professionnelle", "glossaire.html"),
                ("Prévention des risques professionnels", "prevention-risques.html"),
            ]),
            ("Informations légales et aide", "informations.html", [
                ("À propos et informations légales", "informations.html"),
                ("Qui sommes-nous ?", "qui-sommes-nous.html"),
                ("Comment fonctionne Comparateur Pro ?", "fonctionnement.html"),
                ("Politique de confidentialité", "confidentialite.html"),
                ("Mentions légales", "mentions-legales.html"),
                ("Gestion des cookies", "cookies.html"),
                ("Réclamations et médiation", "reclamations.html"),
                ("Nous contacter", "nous-contacter.html"),
            ]),
        ],
    },
]

def build_header():
    """En-tête unifié (navigation cible à 5 rubriques + CTA) pour toutes les pages."""
    parts = []
    parts.append('<a class="skip-link" href="#contenu">Aller au contenu principal</a>')
    parts.append('<header class="header">')
    parts.append('<div class="header-top"><div class="container header-top-inner">')
    parts.append('<a aria-label="ComparateurPro, accueil" class="logo" href="index.html"><img alt="ComparateurPro" src="assets/logo-comparateurpro.png" width="220" height="55"/></a>')
    parts.append('<div class="audience-nav"><strong>Mise en relation en assurance professionnelle</strong><span>Présentez votre besoin à des assureurs</span></div>')
    parts.append('<a class="header-compare" href="#demande">Préparer ma demande <span aria-hidden="true">→</span></a>')
    parts.append('<button aria-controls="navigation" aria-expanded="false" aria-label="Ouvrir le menu" class="menu-toggle" type="button">☰</button>')
    parts.append('</div></div>')
    parts.append('<div class="header-bottom"><nav aria-label="Navigation principale" class="container" id="navigation">')
    for item in NAV:
        parts.append(f'<button aria-controls="{item["id"]}" aria-expanded="false" class="{item["cls"]}" type="button">{e(item["button"])}</button>')
    parts.append('<div class="activity-menu mega-menu" hidden="" id="assurances-menu"><div class="container activity-menu-inner mega-menu-grid">')
    first = True
    for title, overview, links in NAV[0]["cols"]:
        parts.append('<div class="mega-col">')
        if overview:
            parts.append(f'<a class="menu-overview" href="{overview}">{e(title)} →</a>')
        else:
            parts.append(f'<span class="menu-overview">{e(title)}</span>')
        for label, href in links:
            parts.append(f'<a href="{href}">{e(label)}</a>')
        parts.append('</div>')
        first = False
    parts.append('</div></div>')
    for item in NAV[1:]:
        parts.append(f'<div class="activity-menu mega-menu" hidden="" id="{item["id"]}"><div class="container activity-menu-inner mega-menu-grid">')
        for title, overview, links in item["cols"]:
            parts.append('<div class="mega-col">')
            parts.append(f'<a class="menu-overview" href="{overview}">{e(title)} →</a>')
            for label, href in links:
                parts.append(f'<a href="{href}">{e(label)}</a>')
            parts.append('</div>')
        parts.append('</div></div>')
    parts.append('</nav></div></header>')
    return "".join(parts)

def build_footer():
    return (
        '<footer class="brand-footer"><div class="container brand-footer-inner">'
        '<div><a aria-label="ComparateurPro, accueil" href="index.html"><img alt="ComparateurPro" src="assets/logo-comparateurpro.png" width="210" height="52"/></a>'
        '<p>Des repères pour protéger votre activité professionnelle.</p></div>'
        '<div><h2><a href="assurances.html">Explorer</a></h2>'
        '<a href="assurances.html">Assurances à comparer</a>'
        '<a href="assurance-professionnels.html">Votre métier</a>'
        '<a href="assurance-entreprise.html">Votre entreprise</a>'
        '<a href="besoins.html">Votre besoin</a>'
        '<a href="comparatifs.html">Conseils et guides</a></div>'
        '<div><h2>Vous informer</h2>'
        '<a href="faq.html">Questions / réponses</a>'
        '<a href="contact.html">Devis et mise en relation</a>'
        '<a href="nous-contacter.html">Nous contacter</a>'
        '<a href="mentions-legales.html">Mentions légales</a>'
        '<a href="confidentialite.html">Politique de confidentialité</a>'
        '<a href="cookies.html">Gestion des cookies</a></div>'
        '<div><h2>Assistance</h2>'
        '<a href="assistance.html">Aide et contact</a>'
        '<a href="reclamations.html">Réclamations et médiation</a>'
        '<a href="accessibilite.html">Accessibilité</a>'
        '<a href="#top">Retour en haut ↑</a></div>'
        '</div><div class="container footer-end">ComparateurPro © 2026 · Mise en relation avec des assureurs partenaires, sans souscription directe.</div></footer>'
    )

def json_ld(file, title, desc, crumbs, faq=None):
    graph = [{
        "@type": "WebPage",
        "@id": f"{SITE_ORIGIN}{file}#webpage",
        "url": f"{SITE_ORIGIN}{file}",
        "name": title,
        "description": desc,
        "inLanguage": "fr-FR",
        "isPartOf": {"@id": f"{SITE_ORIGIN}#website"},
    }, {
        "@type": "WebSite",
        "@id": f"{SITE_ORIGIN}#website",
        "url": SITE_ORIGIN,
        "name": "ComparateurPro",
        "inLanguage": "fr-FR",
    }]
    if crumbs:
        items = []
        for i, (href, label) in enumerate(crumbs + [(file, title.split(" | ")[0])], 1):
            items.append({"@type": "ListItem", "position": i, "name": label, "item": f"{SITE_ORIGIN}{href}"})
        graph.append({"@type": "BreadcrumbList", "itemListElement": items})
    if faq:
        graph.append({
            "@type": "FAQPage",
            "@id": f"{SITE_ORIGIN}{file}#faq",
            "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                for q, a in faq
            ],
        })
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, separators=(",", ":"))

def head(file, title, desc, crumbs, robots=None, extra_image="assets/hero.webp", faq=None):
    canonical = f"{SITE_ORIGIN}{file}"
    parts = [
        '<!doctype html>',
        '<html lang="fr">',
        '<head>',
        '<meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        f'<meta name="description" content="{e(desc)}">',
        f'<title>{e(title)}</title>',
        '<meta name="theme-color" content="#152b45">',
    ]
    if robots:
        parts.append(f'<meta name="robots" content="{e(robots)}">')
    parts += [
        f'<link rel="canonical" href="{canonical}">',
        f'<meta property="og:type" content="website">',
        f'<meta property="og:site_name" content="ComparateurPro">',
        f'<meta property="og:title" content="{e(title)}">',
        f'<meta property="og:description" content="{e(desc)}">',
        f'<meta property="og:url" content="{canonical}">',
        f'<meta property="og:image" content="https://www.comparateurpro.fr/site-assurances/{extra_image}">',
        f'<meta name="twitter:card" content="summary_large_image">',
        '<link rel="preload" href="assets/fonts/Manrope.woff2" as="font" type="font/woff2" crossorigin>',
        '<link rel="stylesheet" href="style.css">',
        '<link rel="stylesheet" href="pages.css">',
        '<link rel="stylesheet" href="compare.css">',
        '<script defer src="script.js"></script>',
        '<script defer src="sms-verification.js"></script>',
        f'<script type="application/ld+json">{json_ld(file, title, desc, crumbs, faq)}</script>',
        '</head>',
    ]
    return "\n".join(parts)

def form_data(fd):
    return f'<script type="application/json" id="topic-form-data">{json.dumps(fd, ensure_ascii=False)}</script>'

def body_html(text):
    """Échappe le texte tout en autorisant quelques balises de mise en forme (strong, a, em)."""
    import re as _re
    tokens = _re.split(r'(<a\b[^>]*>.*?</a>|<strong>.*?</strong>|<em>.*?</em>)', text, flags=_re.S)
    out = []
    for tok in tokens:
        if not tok:
            continue
        if _re.fullmatch(r'<a\b[^>]*>.*?</a>|<strong>.*?</strong>|<em>.*?</em>', tok, flags=_re.S):
            out.append(tok)
        else:
            out.append(e(tok))
    return ''.join(out)

def breadcrumb_html(crumbs, current_label):
    parts = ['<nav aria-label="Fil d’Ariane" class="page-breadcrumb container">']
    for href, label in crumbs:
        parts.append(f'<a href="{href}">{e(label)}</a><span aria-hidden="true">›</span>')
    parts.append(f'<span aria-current="page">{e(current_label)}</span></nav>')
    return "".join(parts)

FORM_NOTE = "ComparateurPro facilite la mise en relation avec un ou plusieurs assureurs susceptibles d’étudier votre demande. La transmission dépend des partenaires disponibles ; chaque assureur décide librement des suites. Aucune proposition n’est garantie."
LEGAL_NOTE = "ComparateurPro est un service de mise en relation : il ne vend ni ne gère aucun contrat d’assurance. Pour toute question sur un contrat, une cotisation ou un sinistre, adressez-vous à votre assureur."

def hero_html(eyebrow, h1, lead, image, alt, cta="Décrire mon besoin", note=None):
    note = FORM_NOTE if note is None else note
    note_html = f'<span class="page-compare-note">{e(note)}</span>' if note else ''
    button_html = f'<a class="page-button" href="#demande">{e(cta)} <span aria-hidden="true">→</span></a>' if cta else ''
    return (
        f'<section class="page-hero"><img src="{image}" alt="{e(alt)}" fetchpriority="high" width="1200" height="800">'
        '<div class="page-hero-shade"></div>'
        f'<div class="container page-hero-content"><span class="page-eyebrow">{e(eyebrow)}</span>'
        f'<h1>{e(h1)}</h1><p>{e(lead)}</p>'
        f'{note_html}{button_html}</div></section>'
    )

def cards_html(eyebrow, title, intro, cards):
    """Grille de cartes (jump-grid) : cards = [(href, number, label), ...]."""
    parts = [f'<section class="page-solutions" id="solutions"><div class="container"><div class="section-heading"><div><span class="section-eyebrow">{e(eyebrow)}</span><h2>{e(title)}</h2></div><p>{e(intro)}</p></div><div class="jump-grid">']
    for href, number, label in cards:
        parts.append(f'<a class="jump-card" href="{href}"><span>{e(number)}</span><strong>{e(label)}</strong><i aria-hidden="true">↗</i></a>')
    parts.append('</div></div></section>')
    return "".join(parts)

def details_html(sections):
    """Sections détaillées : [(eyebrow, title, [paragraphs], [list items] or None), ...]."""
    parts = ['<div class="container page-details">']
    for i, (eyebrow, title, paragraphs, items) in enumerate(sections, 1):
        parts.append(f'<section class="detail-section" id="point-{i}"><div class="detail-aside"><span class="detail-number">{e(eyebrow)}</span><h2>{e(title)}</h2></div><div class="detail-body">')
        for p in paragraphs:
            parts.append(f'<p>{body_html(p)}</p>')
        if items:
            parts.append('<ul>' + ''.join(f'<li>{body_html(it)}</li>' for it in items) + '</ul>')
        parts.append('</div></section>')
    parts.append('</div>')
    return "".join(parts)

def checklist_html(title, items):
    return (
        f'<section class="topic-detail container"><div class="topic-lead"><span class="section-eyebrow">À PRÉPARER</span>'
        f'<h2>Ce que l’assureur devra comprendre de votre situation</h2>'
        f'<p>Plus votre demande décrit précisément votre activité, vos biens et les personnes concernées, plus les assureurs peuvent étudier les garanties adaptées. Les éléments ci-contre servent de liste de préparation.</p></div>'
        f'<aside class="topic-checklist"><h2>{e(title)}</h2><ul>' + ''.join(f'<li>{it}</li>' for it in items) + '</ul></aside></section>'
    )

def faq_html(title, faq, intro="Les réponses sont générales : vérifiez les conditions du contrat et la disponibilité des offres dans votre situation."):
    parts = [f'<section class="page-faq"><div class="container faq-inner"><div><span class="section-eyebrow">RÉPONSES PRATIQUES</span><h2>{e(title)}</h2><p>{e(intro)}</p></div><div>']
    for q, a in faq:
        parts.append(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>')
    parts.append('</div></div></section>')
    return "".join(parts)

def related_html(eyebrow, title, links, note=None):
    parts = [f'<section class="topic-related"><div class="container"><span class="section-eyebrow">{e(eyebrow)}</span><h2>{e(title)}</h2><div class="topic-related-grid">']
    for href, label in links:
        parts.append(f'<a href="{href}">{e(label)} <span aria-hidden="true">↗</span></a>')
    parts.append('</div></div></section>')
    return "".join(parts)

def table_html(caption, headers, rows):
    parts = [f'<div class="topic-table-wrap"><table class="topic-table"><caption>{e(caption)}</caption><thead><tr>' + ''.join(f'<th scope="col">{e(h)}</th>' for h in headers) + '</tr></thead><tbody>']
    for row in rows:
        parts.append('<tr>' + ''.join(f'<td>{c}</td>' for c in row) + '</tr>')
    parts.append('</tbody></table></div>')
    return "".join(parts)

def disclaimer_html(text=None):
    text = text or "Ces informations sont générales et ne constituent ni une offre d’assurance ni un conseil personnalisé. Les garanties et conditions dépendent des contrats et de la disponibilité réelle des offres."
    return f'<section class="container topic-disclaimer"><p>{e(text)}</p></section>'

# Formulaire par défaut pour les pages créées qui portent un formulaire de mise en relation
# sans configuration dédiée : les questions restent génériques et ne préjugent aucune offre.
DEFAULT_FORM = {
    "title": "Présenter mon besoin d’assurance professionnelle",
    "category": "Assurance professionnelle",
    "questionOne": "Quel est votre secteur d’activité ?",
    "optionsOne": [
        "Bâtiment et travaux publics", "Commerce et restauration", "Industrie et artisanat",
        "Services, conseil et numérique", "Transport et logistique",
        "Profession libérale et santé", "Autre activité",
    ],
    "questionTwo": "Quelle protection souhaitez-vous étudier ?",
    "optionsTwo": [
        "Responsabilité civile professionnelle", "Local, biens et matériel",
        "Véhicule et flotte professionnels", "Cyber risques", "Protection des salariés",
        "Prévoyance et complémentaire santé", "Plusieurs protections à comparer",
    ],
}

def build_page(spec):
    """Construit une page complète à partir d'une spécification de contenu."""
    file = spec["file"]
    if not spec.get("no_form") and not spec.get("form"):
        spec = dict(spec, form=DEFAULT_FORM)
    crumbs = spec.get("crumbs", [("index.html", "Accueil")])
    h = head(file, spec["title"], spec["desc"], crumbs, robots=spec.get("robots"), extra_image=spec.get("hero_img", "assets/hero.webp"), faq=spec.get("faq"))
    body_attr = ' class="page-info"' if spec.get("no_form") else ''
    # Une page sans formulaire n'injecte pas de formulaire de lead (script.js) ; une page
    # avec formulaire doit soit définir 'form', soit réutiliser une configuration existante.
    data_attr = ' data-lead-form="off"' if spec.get("no_form") else ''
    parts = [h, f'<body id="top"{body_attr}{data_attr}>']
    if spec.get("form"):
        parts.append(form_data(spec["form"]))
    parts.append(build_header())
    parts.append('<main id="contenu">')
    parts.append(breadcrumb_html(crumbs, spec.get("crumb_current", spec["h1"].split(" : ")[0].split(" ?")[0])))
    cta = "Préparer ma demande" if spec.get("no_form") and not spec.get("cta_href") else spec.get("cta", "Décrire mon besoin")
    if spec.get("no_form"):
        cta_href = spec.get("cta_href", "contact.html")
        cta_label = spec.get("cta", "Nous contacter")
        note = spec.get("hero_note", LEGAL_NOTE)
        note_html = f'<span class="page-compare-note">{e(note)}</span>' if note else ''
        button_html = f'<a class="page-button" href="{cta_href}">{e(cta_label)} <span aria-hidden="true">→</span></a>' if cta_label else ''
        parts.append(
            f'<section class="page-hero"><img src="{spec.get("hero_img", "assets/services.webp")}" alt="{e(spec.get("hero_alt", ""))}" fetchpriority="high" width="1200" height="800">'
            '<div class="page-hero-shade"></div>'
            f'<div class="container page-hero-content"><span class="page-eyebrow">{e(spec["eyebrow"])}</span>'
            f'<h1>{e(spec["h1"])}</h1><p>{e(spec["lead"])}</p>'
            f'{note_html}{button_html}</div></section>'
        )
    else:
        parts.append(hero_html(spec["eyebrow"], spec["h1"], spec["lead"], spec.get("hero_img", "assets/hero.webp"), spec.get("hero_alt", spec["h1"]), cta, note=spec.get("hero_note")))
    if spec.get("intro"):
        parts.append(f'<section class="page-intro container"><span class="section-eyebrow">{e(spec.get("intro_eyebrow", "COMPRENDRE VOTRE BESOIN"))}</span><h2>{e(spec["intro"][0])}</h2><p>{spec["intro"][1]}</p></section>')
    if spec.get("cards"):
        parts.append(cards_html(spec.get("cards_eyebrow", "LES SOLUTIONS À EXAMINER"), spec.get("cards_title", "Explorer les protections"), spec.get("cards_intro", "Choisissez un sujet pour en savoir plus."), spec["cards"]))
    if spec.get("sections"):
        parts.append(details_html(spec["sections"]))
    if spec.get("checklist"):
        parts.append(checklist_html(spec.get("checklist_title", "Avant de contacter un assureur"), spec["checklist"]))
    if spec.get("tables"):
        for t in spec["tables"]:
            parts.append(f'<section class="container">{table_html(t["caption"], t["headers"], t["rows"])}</section>')
    if spec.get("faq"):
        parts.append(faq_html(spec.get("faq_title", "Questions fréquentes"), spec["faq"], spec.get("faq_intro", "Les réponses sont générales : vérifiez les conditions du contrat et la disponibilité des offres dans votre situation.")))
    if spec.get("related"):
        parts.append(related_html(spec.get("related_eyebrow", "POUR ALLER PLUS LOIN"), spec.get("related_title", "Pages liées"), spec["related"]))
    parts.append(disclaimer_html(spec.get("disclaimer")))
    parts.append('</main>')
    parts.append(build_footer())
    parts.append('</body></html>')
    return "\n".join(parts) + "\n"
