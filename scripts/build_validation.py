#!/usr/bin/env python3
"""Deck de validation PME Cert : personas, funnel, KPI, analytics.

Relancer depuis la racine : .venv/bin/python scripts/build_validation.py
Le fichier produit va dans archive/. Slides-Programme.pptx est la version validée.
Le fond de référence est docs/cadrage.md.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Emu, Inches

from build_deck import (
    BG,
    CREAM_TEXT,
    FONT,
    FONT_MED,
    FONT_SEMI,
    GREEN,
    GREEN_MID,
    HAIR,
    INK,
    MUTED,
    NAV_OFF,
    SLIDE_H,
    SLIDE_W,
    SOFT,
    WHITE,
    add_text,
    add_title,
    apply_run,
    card,
    new_slide,
    pill,
    rect,
    rgb,
)

OUT = Path(__file__).resolve().parents[1] / "archive" / "PME-Cert-validation.pptx"
TOTAL = 11
CHAPTERS = ["Cadrage", "Personas", "Parcours", "KPI"]

# Bleu ardoise à la place du pêche, qui lisait comme un jaune.
ACCENT = rgb("1F4E79")
ACCENT_SOFT = rgb("E4EEF6")
ACCENT_ON_GREEN = rgb("C5D9EE")
TEAM = ["Oscar André", "Charles Benoel", "Hugo Chausteur", "Max Salomon"]


def add_header(slide, active: int) -> None:
    rect(slide, 0, 0, SLIDE_W, 0.46, GREEN)
    add_text(
        slide, 0.58, 0.08, 5.6, 0.30,
        "PME CERT   ·   VALIDATION",
        font=FONT_MED, size=11, color=CREAM_TEXT, anchor="middle",
    )
    widths = [0.95, 1.05, 0.98, 0.55]
    gap = 0.12
    x = SLIDE_W - 0.48 - sum(widths) - gap * (len(widths) - 1)
    for index, (name, width) in enumerate(zip(CHAPTERS, widths)):
        add_text(
            slide, x, 0.08, width, 0.30, name,
            font=FONT_SEMI if index == active else FONT,
            size=12,
            color=ACCENT_ON_GREEN if index == active else NAV_OFF,
            align="right",
            anchor="middle",
        )
        x += width + gap


def add_takeaway(slide, text: str) -> None:
    rect(slide, 0.58, 6.02, 12.17, 0.50, GREEN, radius=5000)
    rect(slide, 0.72, 6.12, 1.28, 0.30, ACCENT_ON_GREEN, radius=18000)
    add_text(
        slide, 0.72, 6.12, 1.28, 0.30, "À RETENIR",
        font=FONT_SEMI, size=9, color=ACCENT, align="center", anchor="middle", margin=0.0,
    )
    add_text(
        slide, 2.12, 6.06, 10.45, 0.42, text,
        font=FONT, size=13, color=CREAM_TEXT, anchor="middle", margin=0.04,
    )


def add_footer(slide, page: int, note: str) -> None:
    add_text(slide, 0.58, 6.60, 10.35, 0.32, note, size=10, color=MUTED, anchor="middle")
    add_text(
        slide, 11.05, 6.60, 1.70, 0.32, f"{page:02d}   /   {TOTAL:02d}",
        font=FONT_MED, size=11, color=MUTED, align="right", anchor="middle",
    )


def add_line(slide, x, y, w, h, runs, align="left", anchor="middle"):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    frame = box.text_frame
    frame.word_wrap = True
    frame.auto_size = None
    frame.margin_left = Inches(0.02)
    frame.margin_right = Inches(0.02)
    frame.margin_top = Inches(0.01)
    frame.margin_bottom = Inches(0.01)
    body = frame._txBody.find(qn("a:bodyPr"))
    body.set("anchor", {"top": "t", "middle": "ctr", "bottom": "b"}[anchor])
    paragraph = frame.paragraphs[0]
    paragraph.alignment = {"left": PP_ALIGN.LEFT, "center": PP_ALIGN.CENTER, "right": PP_ALIGN.RIGHT}[align]
    for spec in runs:
        run = paragraph.add_run()
        run.text = spec["text"]
        apply_run(
            run,
            spec.get("font", FONT),
            spec.get("size", 14),
            spec.get("bold", False),
            spec.get("color", INK),
        )
    return box


def token(text, size=15):
    return {"text": text, "font": FONT_SEMI, "size": size, "color": ACCENT}


def plain(text, size=15, color=INK, font=FONT):
    return {"text": text, "font": font, "size": size, "color": color}


def chrome(slide, active, title, takeaway, page, note):
    add_header(slide, active)
    add_title(slide, title)
    add_takeaway(slide, takeaway)
    add_footer(slide, page, note)


def slide_cover(prs):
    slide = new_slide(prs)
    rect(slide, 0, 0, SLIDE_W, 0.08, GREEN)

    add_text(
        slide, 0.72, 0.55, 11.9, 0.32,
        "STARTECH    ·    PROJET PME CERT",
        font=FONT_SEMI, size=14, color=ACCENT, anchor="middle",
    )
    add_text(
        slide, 0.72, 1.15, 11.9, 1.70,
        [
            {"text": "Prise de contact", "size": 40, "after": 0},
            {"text": "jusqu’au premier rendez-vous", "size": 36},
        ],
        font=FONT_SEMI, color=GREEN,
    )
    add_text(
        slide, 0.72, 3.10, 11.2, 0.70,
        "Personas, séquence, KPI et analytics pour automatiser une partie des messages, sans rien inventer sur le contact.",
        size=18, color=INK,
    )

    add_text(slide, 0.72, 4.05, 11.9, 0.28, "ÉQUIPE", font=FONT_SEMI, size=12, color=GREEN_MID)
    gap = 0.16
    width = (11.90 - 3 * gap) / 4
    for index, name in enumerate(TEAM):
        x = 0.72 + index * (width + gap)
        card(slide, x, 4.46, width, 0.78)
        add_text(slide, x + 0.08, 4.46, width - 0.16, 0.78, name, font=FONT_SEMI, size=15, color=GREEN, align="center", anchor="middle")

    add_text(
        slide, 0.72, 5.50, 11.9, 0.36,
        "PME Cert     ·     Novembre 2026     ·     Jusqu’au rendez-vous accepté",
        font=FONT_MED, size=15, color=INK, anchor="middle",
    )
    rect(slide, 0.72, 6.15, 11.90, 0.72, GREEN, radius=5000)
    add_text(
        slide, 0.92, 6.15, 11.50, 0.72,
        "Aucun message n’est envoyé avant l’accord sur ce cadre.",
        font=FONT, size=16, color=CREAM_TEXT, align="center", anchor="middle",
    )
    return slide


def slide_intro(prs):
    slide = new_slide(prs)
    chrome(
        slide, 0,
        "Le cadre de cette réunion",
        "Nous présentons la piste avant tout envoi. Rien n’est encore lancé.",
        2,
        "Proposition de travail pour PME Cert.",
    )
    card(slide, 0.58, 1.22, 5.85, 4.62, fill=GREEN)
    add_text(slide, 0.82, 1.48, 5.4, 0.28, "LE RÉSULTAT QUE NOUS SUIVONS", font=FONT_SEMI, size=12, color=ACCENT_ON_GREEN)
    add_text(
        slide, 0.82, 1.95, 5.4, 1.55,
        [
            {"text": "Obtenir", "size": 30, "after": 0},
            {"text": "un premier rendez-vous.", "size": 30},
        ],
        font=FONT_SEMI, color=CREAM_TEXT,
    )
    add_text(
        slide, 0.82, 3.85, 5.4, 1.5,
        "Nous préparons et envoyons les messages. L’appel n’intervient qu’après des e-mails restés sans réponse, et il n’est pas obligatoire.",
        size=15, color=CREAM_TEXT,
    )
    limits = [
        ("01", "Pas de nouveaux leads", "La base déjà constituée est la seule source."),
        ("02", "Relais à PME Cert", "La rencontre, la vente et le suivi leur reviennent."),
        ("03", "Pas de chiffre cible", "Nous comptons les rendez-vous acceptés, sans quota."),
    ]
    y = 1.22
    for number, title, body in limits:
        card(slide, 6.60, y, 6.15, 1.46)
        add_text(slide, 6.80, y + 0.16, 0.55, 0.32, number, font=FONT_SEMI, size=14, color=ACCENT)
        add_text(slide, 7.40, y + 0.16, 5.1, 0.32, title, font=FONT_SEMI, size=16, color=GREEN)
        add_text(slide, 6.80, y + 0.62, 5.7, 0.64, body, size=14, color=INK)
        y += 1.58
    return slide


def slide_model(prs):
    slide = new_slide(prs)
    chrome(
        slide, 1,
        "Le persona est le problème à résoudre",
        "Chaque persona correspond à un problème. VCA et ISO 9001 ne font que préciser le message.",
        3,
        "La fonction et le secteur n’entrent dans le message que lorsqu’ils sont connus.",
    )
    problems = [
        ("01", "Marc", "On lui demande un certificat, et il ne sait pas comment l’obtenir."),
        ("02", "Nadia", "Le certificat existe déjà, chez un autre organisme."),
        ("03", "Olivier", "Il ne sait pas que le VCA ou l’ISO 9001 peut le concerner."),
    ]
    gap = 0.14
    width = (12.17 - 2 * gap) / 3
    x = 0.58
    for number, name, body in problems:
        card(slide, x, 1.22, width, 2.55)
        add_text(slide, x + 0.20, 1.40, width - 0.40, 0.28, number, font=FONT_SEMI, size=13, color=ACCENT)
        add_text(slide, x + 0.20, 1.78, width - 0.40, 0.46, name, font=FONT_SEMI, size=22, color=GREEN)
        add_text(slide, x + 0.20, 2.40, width - 0.40, 1.05, body, size=15, color=INK)
        x += width + gap

    add_text(slide, 0.58, 3.96, 10, 0.28, "DEUX MODULES POUR PRÉCISER LE MESSAGE", font=FONT_SEMI, size=11, color=GREEN_MID)
    modules = [
        ("VCA", "Sécurité, chantiers et donneurs d’ordre"),
        ("ISO 9001", "Qualité, processus et relation client"),
        ("Fonction et secteur", "Repris dans le message seulement s’ils sont connus"),
    ]
    gap = 0.14
    width = (12.17 - 2 * gap) / 3
    x = 0.58
    for title, body in modules:
        card(slide, x, 4.34, width, 1.50)
        add_text(slide, x + 0.16, 4.48, width - 0.32, 0.36, title, font=FONT_SEMI, size=16, color=GREEN)
        add_text(slide, x + 0.16, 4.92, width - 0.32, 0.70, body, size=13, color=INK)
        x += width + gap
    return slide


def slide_personas(prs):
    slide = new_slide(prs)
    chrome(
        slide, 1,
        "Trois problèmes, trois profils fictifs",
        "Ces noms sont fictifs, et aucune situation n’est affirmée sur un vrai contact.",
        4,
        "Fiches de travail, à utiliser plus tard pour personnaliser les envois.",
    )
    people = [
        ("MD", "Marc D.", "Dirigeant · fictif", "On lui demande un certificat", [
            ("Problème", "Il sait qu’il doit l’obtenir pour une offre ou un client. Il ne sait pas comment."),
            ("Dans la base", "La société et la fonction. Pas la preuve d’une offre en cours."),
            ("Accroche", "Un certificat demandé pour une offre, sans l’affirmer."),
        ], "L’attestation temporaire vient seulement après confirmation du besoin."),
        ("NK", "Nadia K.", "Qualité · fictif", "Déjà certifiée ailleurs", [
            ("Problème", "Le certificat existe chez un autre organisme. Elle peut vouloir changer."),
            ("Dans la base", "Ni l’organisme actuel, ni la date d’échéance."),
            ("Accroche", "Continuité et souplesse, sans citer l’organisme actuel."),
        ], "Le message ne nomme jamais l’organisme en place."),
        ("OP", "Olivier P.", "Dirigeant · fictif", "Il ne se sent pas concerné", [
            ("Problème", "Il ne sait pas que le VCA ou l’ISO 9001 peut le concerner."),
            ("Dans la base", "Aucun indice sur ce qu’il connaît déjà du sujet."),
            ("Accroche", "Une explication courte, sans pousser vers une vente."),
        ], "Le message reste pédagogique et bref."),
    ]
    gap = 0.14
    width = (12.17 - 2 * gap) / 3
    x = 0.58
    for initials, name, role, tag, fields, note in people:
        card(slide, x, 1.22, width, 4.62)
        rect(slide, x + 0.16, 1.36, 0.42, 0.42, SOFT, shape=MSO_SHAPE.OVAL)
        add_text(slide, x + 0.16, 1.36, 0.42, 0.42, initials, font=FONT_SEMI, size=11, color=GREEN, align="center", anchor="middle", margin=0)
        add_text(slide, x + 0.68, 1.34, width - 0.88, 0.26, name, font=FONT_SEMI, size=15, color=GREEN)
        add_text(slide, x + 0.68, 1.58, width - 0.88, 0.22, role, size=11, color=MUTED)
        pill(slide, x + 0.16, 1.92, width - 0.32, 0.32, tag, GREEN, CREAM_TEXT, size=11)
        fy = 2.38
        for label, value in fields:
            add_text(slide, x + 0.16, fy, width - 0.32, 0.18, label.upper(), font=FONT_SEMI, size=10, color=GREEN_MID)
            add_text(slide, x + 0.16, fy + 0.18, width - 0.32, 0.52, value, size=12, color=INK)
            fy += 0.74
        add_text(slide, x + 0.16, 5.22, width - 0.32, 0.48, note, size=12, color=ACCENT)
        x += width + gap
    return slide


def slide_assignment(prs):
    slide = new_slide(prs)
    chrome(
        slide, 1,
        "On remplit ce que la base contient",
        "Hors de la base, rien n’est présenté comme un fait.",
        5,
        "Champs réels : société, fonction, e-mail, téléphone, profil LinkedIn.",
    )
    columns = [
        ("Connu", GREEN, CREAM_TEXT, [
            "Société",
            "Fonction",
            "E-mail",
            "Téléphone",
            "Profil LinkedIn",
        ]),
        ("Hypothèse", GREEN_MID, CREAM_TEXT, [
            "VCA, si le chantier le suggère",
            "ISO 9001, si la qualité le suggère",
            "Sinon, le certificat reste vide",
            "Le problème est une piste, pas une étiquette",
        ]),
        ("Interdit", INK, CREAM_TEXT, [
            "Inventer un appel d’offres",
            "Inventer un certificat en cours",
            "Nommer un autre organisme",
            "Écrire comme si la situation était connue",
        ]),
    ]
    gap = 0.16
    width = (12.17 - 2 * gap) / 3
    x = 0.58
    for title, fill, color, items in columns:
        card(slide, x, 1.22, width, 4.62)
        rect(slide, x, 1.22, width, 0.62, fill, radius=4000)
        add_text(slide, x + 0.18, 1.22, width - 0.36, 0.62, title, font=FONT_SEMI, size=18, color=color, anchor="middle")
        iy = 2.08
        for item in items:
            rect(slide, x + 0.22, iy + 0.12, 0.10, 0.10, fill, radius=3000)
            add_text(slide, x + 0.46, iy, width - 0.68, 0.55, item, size=14, color=INK, anchor="middle")
            iy += 0.68
        x += width + gap
    return slide


def slide_emails(prs):
    slide = new_slide(prs)
    chrome(
        slide, 2,
        "Aperçu d’un message fictif",
        "Les mots en bleu sont les variables. Seule la première phrase change selon le problème.",
        6,
        "Aucun vrai contact. Pour Marc, l’attestation temporaire n’entre pas dans ce premier message.",
    )
    card(slide, 0.58, 1.22, 12.17, 4.62)
    rect(slide, 0.58, 1.22, 12.17, 0.48, GREEN, radius=4000)
    add_text(slide, 0.82, 1.22, 6.5, 0.48, "Nouveau message", font=FONT_SEMI, size=14, color=CREAM_TEXT, anchor="middle")
    add_text(slide, 7.40, 1.22, 5.05, 0.48, "Fictif", font=FONT_SEMI, size=13, color=ACCENT_ON_GREEN, align="right", anchor="middle")

    rows = [
        ("De", [plain("PME Cert", size=15, font=FONT_MED)]),
        ("À", [token("{prénom}"), plain("   ·   "), token("{société}")]),
        ("Objet", [plain("Certificat "), token("{certificat}"), plain(" pour "), token("{société}")]),
    ]
    y = 1.82
    for label, runs in rows:
        add_text(slide, 0.86, y, 1.15, 0.36, label, font=FONT_SEMI, size=13, color=MUTED, anchor="middle")
        add_line(slide, 2.05, y, 10.3, 0.36, runs)
        y += 0.40
    rect(slide, 0.86, 3.06, 11.60, 0.015, HAIR)

    add_line(slide, 0.86, 3.22, 11.4, 0.38, [plain("Bonjour "), token("{prénom}"), plain(",")])
    add_line(
        slide, 0.86, 3.62, 11.4, 0.70,
        [
            plain("Des clients demandent parfois un certificat "),
            token("{certificat}"),
            plain(" pour travailler avec "),
            token("{société}"),
            plain(". PME Cert accompagne cette obtention, sans présumer de la situation."),
        ],
        anchor="top",
    )
    add_line(
        slide, 0.86, 4.36, 11.4, 0.40,
        [plain("Le pas proposé est un premier rendez-vous.")],
    )
    pill(slide, 0.86, 4.88, 2.55, 0.40, "Prendre rendez-vous", ACCENT, CREAM_TEXT, size=13)
    add_text(slide, 0.86, 5.38, 6, 0.30, "PME Cert", font=FONT_SEMI, size=13, color=GREEN)
    return slide


def slide_funnel(prs):
    slide = new_slide(prs)
    chrome(
        slide, 2,
        "La prise de contact s’arrête au rendez-vous",
        "Notre travail s’arrête au rendez-vous accepté. PME Cert prend le relais à partir de là.",
        7,
        "Les pitchs d’appel ne font pas partie de cette réunion.",
    )
    steps = [
        ("1", "Premier e-mail", "Le message ouvre sur le problème, sans l’affirmer.", "Message"),
        ("2", "Une ou plusieurs relances", "Chaque relance change d’angle, sans répéter le même texte.", "Message"),
        ("3", "Appel, si rien ne répond", "L’appel est un dernier recours, possible mais pas obligatoire.", "Humain"),
        ("4", "PME Cert prend le relais", "Dès le rendez-vous accepté, la rencontre, la vente et le suivi sont les leurs.", "Relais"),
    ]
    y = 1.22
    for number, title, body, kind in steps:
        fill = GREEN if kind == "Message" else (ACCENT if kind == "Humain" else GREEN_MID)
        rect(slide, 0.58, y, 1.15, 1.05, fill, radius=5000)
        add_text(slide, 0.58, y, 1.15, 1.05, number, font=FONT_SEMI, size=22, color=CREAM_TEXT, align="center", anchor="middle")
        add_text(slide, 1.95, y + 0.12, 7.4, 0.36, title, font=FONT_SEMI, size=16, color=GREEN, anchor="middle")
        add_text(slide, 1.95, y + 0.50, 7.4, 0.42, body, size=14, color=INK, anchor="middle")
        pill(slide, 9.70, y + 0.32, 3.05, 0.40, kind, fill, CREAM_TEXT, size=13)
        y += 1.16
    return slide


def slide_automation(prs):
    slide = new_slide(prs)
    chrome(
        slide, 2,
        "On automatise le brouillon, pas la décision",
        "Le brouillon peut être préparé seul. L’envoi, l’appel et le rendez-vous restent une décision humaine.",
        8,
        "Le rendez-vous accepté est transmis à PME Cert, qui conduit la suite.",
    )
    columns = [
        ("Automatisable", GREEN, CREAM_TEXT, [
            "Repérer si VCA ou ISO 9001 est plausible",
            "Remplir le prénom, la société et le certificat",
            "Proposer l’accroche du problème",
            "Préparer la relance tant qu’il n’y a pas de réponse",
        ]),
        ("Avec un humain", ACCENT, CREAM_TEXT, [
            "Relire avant le premier envoi",
            "Lire une réponse",
            "Décider d’arrêter la séquence",
            "Choisir de passer à l’appel, ou non",
        ]),
        ("Humain", INK, CREAM_TEXT, [
            "Passer l’appel en dernier recours",
            "Lire et qualifier la réponse",
            "Transmettre le rendez-vous accepté",
            "La suite est conduite par PME Cert",
        ]),
    ]
    gap = 0.14
    width = (12.17 - 2 * gap) / 3
    x = 0.58
    for title, fill, color, items in columns:
        card(slide, x, 1.22, width, 4.62)
        rect(slide, x, 1.22, width, 0.64, fill, radius=4000)
        add_text(slide, x, 1.22, width, 0.64, title, font=FONT_SEMI, size=16, color=color, align="center", anchor="middle")
        iy = 2.10
        for index, item in enumerate(items, start=1):
            add_text(slide, x + 0.18, iy, 0.40, 0.70, f"{index:02d}", font=FONT_SEMI, size=13, color=ACCENT, anchor="top")
            add_text(slide, x + 0.62, iy, width - 0.84, 0.78, item, size=14, color=INK)
            iy += 0.88
        x += width + gap
    return slide


def slide_kpis(prs):
    slide = new_slide(prs)
    chrome(
        slide, 3,
        "KPI : cinq indicateurs, un critère de succès",
        "Le critère de succès est le rendez-vous accepté. Aucun seuil chiffré n’est fixé avant les premiers envois.",
        9,
        "Définitions à retenir. Aucun volume réel n’est encore connu.",
    )
    rows = [
        ("Réception", "Le message est délivré", "L’adresse est utilisable", False),
        ("Lecture", "Le message a été ouvert", "Signal faible, jamais un succès à lui seul", False),
        ("Réponse", "Le contact a répondu", "La séquence passe en traitement humain", False),
        ("Réponse positive", "Le contact veut en parler", "Le problème proposé a trouvé un écho", False),
        ("Rendez-vous accepté", "Le contact accepte l’échange", "Seul critère de succès du projet", True),
    ]
    rect(slide, 0.58, 1.22, 12.17, 0.42, GREEN, radius=4000)
    add_text(slide, 0.74, 1.22, 2.7, 0.42, "Indicateur", font=FONT_SEMI, size=13, color=CREAM_TEXT, anchor="middle")
    add_text(slide, 3.50, 1.22, 4.3, 0.42, "Ce qu’il mesure", font=FONT_SEMI, size=13, color=CREAM_TEXT, anchor="middle")
    add_text(slide, 8.00, 1.22, 4.5, 0.42, "Comment on s’en sert", font=FONT_SEMI, size=13, color=CREAM_TEXT, anchor="middle")
    y = 1.76
    for name, measure, reading, strong in rows:
        fill = GREEN if strong else WHITE
        name_color = CREAM_TEXT if strong else GREEN
        body = CREAM_TEXT if strong else INK
        rect(slide, 0.58, y, 12.17, 0.72, fill, radius=4000, line=None if strong else HAIR)
        add_text(slide, 0.74, y, 2.7, 0.72, name, font=FONT_SEMI, size=14, color=name_color, anchor="middle")
        add_text(slide, 3.50, y, 4.3, 0.72, measure, size=14, color=body, anchor="middle")
        add_text(slide, 8.00, y, 4.5, 0.72, reading, size=14, color=body, anchor="middle")
        y += 0.80
    return slide


def slide_analytics(prs):
    slide = new_slide(prs)
    chrome(
        slide, 3,
        "Analytics : Excel, l’envoi et GA4",
        "Excel garde le suivi. GA4 mesure le clic et le rendez-vous pris en ligne.",
        10,
        "Même repères des deux côtés : persona, certificat et étape.",
    )
    blocks = [
        ("01", "Excel Online", "Le classeur reste sur place, sans téléchargement. On y ajoute persona, certificat, étape et statut. L’envoi, la réponse et le rendez-vous pris par téléphone y sont notés."),
        ("02", "Power Automate", "Un flux lit les lignes à envoyer, compose le mail dans Outlook, l’expédie, puis réécrit la date et le statut. Le lien du rendez-vous emporte les trois repères de la ligne."),
        ("03", "GA4", "Une balise sur la page de rendez-vous. La visite arrive avec ces repères, et la confirmation envoie l’événement rendez_vous_accepte. GA4 ne voit ni l’ouverture du mail, ni la réponse."),
    ]
    gap = 0.14
    width = (12.17 - 2 * gap) / 3
    x = 0.58
    for number, title, body in blocks:
        card(slide, x, 1.22, width, 3.05)
        add_text(slide, x + 0.18, 1.38, width - 0.36, 0.26, number, font=FONT_SEMI, size=13, color=ACCENT)
        add_text(slide, x + 0.18, 1.68, width - 0.36, 0.40, title, font=FONT_SEMI, size=18, color=GREEN)
        add_text(slide, x + 0.18, 2.20, width - 0.36, 1.85, body, size=13, color=INK)
        x += width + gap

    card(slide, 0.58, 4.42, 12.17, 1.42, fill=ACCENT_SOFT)
    add_text(slide, 0.80, 4.54, 11.75, 0.28, "COMMENT LES TROIS SE RELIENT", font=FONT_SEMI, size=12, color=ACCENT)
    add_text(
        slide, 0.80, 4.88, 11.75, 0.80,
        "Persona, certificat et étape sont dans la ligne Excel et dans l’adresse du lien. GA4 classe ainsi le clic et le rendez-vous en ligne. La lecture n’est recopiée dans Excel que si Outlook la fournit. La réponse et le rendez-vous pris par téléphone sont saisis dans le statut.",
        size=14, color=INK,
    )
    return slide


def slide_close(prs):
    slide = new_slide(prs)
    chrome(
        slide, 3,
        "Ce que nous proposons de retenir",
        "Ce cadre sert de base aux prochains envois. Rien ne part avant qu’il soit arrêté.",
        11,
        "Suite de la réunion : ajuster ces quatre points, puis préparer les messages.",
    )
    points = [
        ("01", "Les problèmes", "Trois problèmes guident les messages : le certificat demandé, le certificat déjà obtenu ailleurs, et le sujet encore inconnu."),
        ("02", "La retenue", "Le message ne reprend que la société, la fonction, l’e-mail, le téléphone et LinkedIn. Tout le reste est une hypothèse."),
        ("03", "La séquence", "Premier e-mail, relances, puis appel seulement sans réponse. Au rendez-vous accepté, PME Cert prend le relais."),
        ("04", "Les KPI", "Réception, lecture, réponse, réponse positive, rendez-vous accepté. Excel porte le suivi, GA4 le clic et le rendez-vous en ligne."),
    ]
    gap_x = 0.16
    gap_y = 0.16
    width = (12.17 - gap_x) / 2
    height = 2.15
    for index, (number, title, body) in enumerate(points):
        col = index % 2
        row = index // 2
        x = 0.58 + col * (width + gap_x)
        y = 1.22 + row * (height + gap_y)
        card(slide, x, y, width, height)
        add_text(slide, x + 0.22, y + 0.22, 0.7, 0.40, number, font=FONT_SEMI, size=16, color=ACCENT)
        add_text(slide, x + 0.95, y + 0.24, width - 1.25, 0.40, title, font=FONT_SEMI, size=18, color=GREEN, anchor="middle")
        add_text(slide, x + 0.22, y + 0.85, width - 0.44, 1.05, body, size=15, color=INK)
    return slide


def build() -> Presentation:
    prs = Presentation()
    prs.slide_width = Emu(12192000)
    prs.slide_height = Emu(6858000)
    prs.core_properties.title = "Prise de contact jusqu’au premier rendez-vous – PME Cert"
    prs.core_properties.subject = "Personas, séquence, KPI et analytics"
    prs.core_properties.author = " · ".join(TEAM)
    prs.core_properties.category = "Validation"
    slide_cover(prs)
    slide_intro(prs)
    slide_model(prs)
    slide_personas(prs)
    slide_assignment(prs)
    slide_emails(prs)
    slide_funnel(prs)
    slide_automation(prs)
    slide_kpis(prs)
    slide_analytics(prs)
    slide_close(prs)
    return prs


if __name__ == "__main__":
    presentation = build()
    presentation.save(OUT)
    print(f"Wrote {OUT} · {len(presentation.slides)} slides")
