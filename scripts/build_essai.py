#!/usr/bin/env python3
"""Deck d'essai du pipeline PME Cert.

Relancer : .venv/bin/python scripts/build_essai.py
Produit Slides-Essai-Pipeline.pptx à la racine. Ne touche pas Slides-Programme.pptx.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE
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
    card,
    new_slide,
    pill,
    rect,
    rgb,
)

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "Slides-Essai-Pipeline.pptx"
SHOTS = ROOT / "archive" / "mvp-shots"
LOGO = ROOT / "images.png"

TOTAL = 12
CHAPTERS = ["Essai", "Registre", "Messages", "Flux", "Suite"]
ACCENT = rgb("1F4E79")
ACCENT_SOFT = rgb("E4EEF6")
ACCENT_ON_GREEN = rgb("C5D9EE")
TEAM = ["Oscar André", "Charles Benoel", "Hugo Chausteur", "Max Salomon"]


def add_header(slide, active: int) -> None:
    rect(slide, 0, 0, SLIDE_W, 0.46, GREEN)
    add_text(
        slide, 0.58, 0.08, 5.8, 0.30,
        "PME CERT   ·   ESSAI DU PIPELINE",
        font=FONT_MED, size=11, color=CREAM_TEXT, anchor="middle",
    )
    widths = [0.92, 1.10, 1.20, 0.78, 0.78]
    gap = 0.08
    x = SLIDE_W - 0.50 - sum(widths) - gap * (len(widths) - 1)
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
        font=FONT_SEMI, size=9, color=GREEN, align="center", anchor="middle", margin=0.0,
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


def chrome(slide, active, title, takeaway, page, note):
    add_header(slide, active)
    add_title(slide, title)
    add_takeaway(slide, takeaway)
    add_footer(slide, page, note)


def add_picture(slide, path: Path, x, y, w=None, h=None):
    kwargs = {}
    if w is not None:
        kwargs["width"] = Inches(w)
    if h is not None:
        kwargs["height"] = Inches(h)
    return slide.shapes.add_picture(str(path), Inches(x), Inches(y), **kwargs)


def mini_table(slide, x, y, w, rows, col_w, header_fill=GREEN):
    """rows: list of lists of cell texts. First row = header."""
    row_h = 0.36
    for r, row in enumerate(rows):
        yy = y + r * row_h
        fill = header_fill if r == 0 else (SOFT if r % 2 else WHITE)
        color = CREAM_TEXT if r == 0 else INK
        font = FONT_SEMI if r == 0 else FONT
        size = 11 if r == 0 else 12
        xx = x
        for c, cell in enumerate(row):
            cw = col_w[c]
            rect(slide, xx, yy, cw, row_h, fill, line=HAIR, line_pt=0.5)
            add_text(
                slide, xx + 0.04, yy, cw - 0.08, row_h, cell,
                font=font, size=size, color=color, anchor="middle", margin=0.01,
            )
            xx += cw
    return y + len(rows) * row_h


# ---------------------------------------------------------------------------
# Slides
# ---------------------------------------------------------------------------

def slide_cover(prs):
    slide = new_slide(prs)
    rect(slide, 0, 0, SLIDE_W, 0.08, GREEN)
    add_text(
        slide, 0.72, 0.55, 11.9, 0.32,
        "STARTECH   ·   PME CERT",
        font=FONT_SEMI, size=13, color=GREEN_MID, anchor="middle",
    )
    add_text(
        slide, 0.72, 1.10, 11.9, 1.35,
        "Essai du pipeline\nde prise de contact",
        font=FONT_SEMI, size=40, color=GREEN, anchor="top",
    )
    add_text(
        slide, 0.72, 2.70, 11.0, 0.70,
        "Ce qui tourne déjà en test, comment le registre et les messages\ns’enchaînent, et ce qu’il reste pour brancher la production.",
        size=16, color=INK,
    )
    add_text(slide, 0.72, 3.70, 11.9, 0.28, "ÉQUIPE", font=FONT_SEMI, size=12, color=GREEN_MID)
    width = 2.85
    gap = 0.18
    for i, name in enumerate(TEAM):
        x = 0.72 + i * (width + gap)
        card(slide, x, 4.08, width, 0.72)
        add_text(
            slide, x + 0.08, 4.08, width - 0.16, 0.72, name,
            font=FONT_SEMI, size=14, color=GREEN, align="center", anchor="middle",
        )
    rect(slide, 0.72, 5.15, 11.90, 0.95, GREEN, radius=5000)
    add_text(
        slide, 0.92, 5.15, 11.50, 0.95,
        "Essai uniquement  ·  trois contacts fictifs  ·  envoi vers max.salomon@ulb.be\nAucun client réel contacté. DATABASE.xlsx n’est pas utilisée.",
        font=FONT_MED, size=15, color=CREAM_TEXT, align="center", anchor="middle",
    )
    return slide


def slide_scope(prs):
    slide = new_slide(prs)
    chrome(
        slide, 0,
        "Ce que l’essai couvre",
        "Le pipeline s’arrête au premier rendez-vous accepté. Ensuite, PME Cert tient la suite.",
        2,
        "Périmètre de l’essai",
    )
    items = [
        ("01", "Base existante", "Trois lignes fictives dans un Excel OneDrive. Pas de nouveaux leads."),
        ("02", "Envoi contrôlé", "Une personne pose statut « pret », puis un flux envoie les mails."),
        ("03", "Retour dans le registre", "Une réponse entrante marque la ligne « réponse à lire »."),
        ("04", "Hors essai", "Vente, suivi post-RDV, et l’ERP Airtable de PME Cert."),
    ]
    for i, (number, title, body) in enumerate(items):
        x = 0.58 + (i % 2) * 6.30
        y = 1.22 + (i // 2) * 2.28
        card(slide, x, y, 6.10, 2.10)
        add_text(slide, x + 0.22, y + 0.28, 0.70, 0.36, number, font=FONT_SEMI, size=16, color=ACCENT)
        add_text(slide, x + 1.00, y + 0.28, 4.8, 0.36, title, font=FONT_SEMI, size=18, color=GREEN, anchor="middle")
        add_text(slide, x + 0.22, y + 0.90, 5.66, 0.90, body, size=15, color=INK)
    return slide


def slide_architecture(prs):
    slide = new_slide(prs)
    chrome(
        slide, 0,
        "Architecture de l’essai",
        "Un seul endroit pour suivre : le classeur. Deux flux Power Automate autour.",
        3,
        "Vue d’ensemble",
    )
    blocks = [
        (0.58, "Registre", "suivi.xlsx\nOneDrive ULB", "Source unique de la ligne : étape, statut, dates, qualification."),
        (4.70, "Envoi", "Envoyer les\nlignes prêtes", "Lit statut = pret, envoie Outlook, réécrit la ligne."),
        (8.82, "Retours", "Noter les\nretours", "Lit la boîte ULB, rattache la réponse à la société, marque la ligne."),
    ]
    for x, title, tool, body in blocks:
        card(slide, x, 1.22, 3.90, 3.40)
        rect(slide, x, 1.22, 3.90, 0.58, GREEN, radius=4000)
        add_text(slide, x, 1.22, 3.90, 0.58, title, font=FONT_SEMI, size=16, color=CREAM_TEXT, align="center", anchor="middle")
        add_text(slide, x + 0.22, 2.00, 3.46, 0.90, tool, font=FONT_SEMI, size=18, color=GREEN, align="center")
        add_text(slide, x + 0.22, 3.10, 3.46, 1.20, body, size=14, color=INK, align="center")
    add_text(
        slide, 0.58, 4.85, 12.17, 0.90,
        "Le bouton ouvre pme-cert.be/contact/. On ne compte pas sur un signal « lu ».\nLes indicateurs solides : envoi, réponse, qualification humaine dans le classeur.",
        size=14, color=MUTED, align="center",
    )
    return slide


def slide_columns(prs):
    slide = new_slide(prs)
    chrome(
        slide, 1,
        "Le registre : ce que chaque colonne fait",
        "Le classeur porte à la fois le contact et l’état de la piste.",
        4,
        "Structure de suivi.xlsx",
    )
    left = [
        ("Identité", "id, société, prénom, nom, rôle, e-mail, LinkedIn"),
        ("Hypothèses", "certificat, persona, activité — jamais affirmés comme faits"),
        ("Pilotage", "étape, statut, dates d’envoi, dernier événement, qualification"),
    ]
    for i, (title, body) in enumerate(left):
        y = 1.22 + i * 1.45
        card(slide, 0.58, y, 6.00, 1.30)
        add_text(slide, 0.78, y + 0.22, 5.6, 0.32, title, font=FONT_SEMI, size=16, color=GREEN)
        add_text(slide, 0.78, y + 0.62, 5.6, 0.48, body, size=14, color=INK)

    card(slide, 6.80, 1.22, 5.95, 4.55)
    add_text(slide, 7.00, 1.40, 5.55, 0.32, "STATUTS UTILES", font=FONT_SEMI, size=12, color=ACCENT)
    statuses = [
        ("pret", "Relu, prêt à partir"),
        ("mail_1_envoye", "Premier message parti"),
        ("mail_2_envoye", "Message adapté parti"),
        ("mail_3_envoye", "Rappel parti"),
        ("réponse à lire", "Retour entrant, à qualifier"),
        ("rendez-vous accepté", "Remise à PME Cert"),
        ("refus", "Arrêt des deux canaux"),
    ]
    for i, (code, meaning) in enumerate(statuses):
        y = 1.88 + i * 0.48
        pill(slide, 7.00, y, 2.55, 0.34, code, SOFT, GREEN, size=11)
        add_text(slide, 9.70, y, 2.80, 0.34, meaning, size=13, color=INK, anchor="middle")
    return slide


def slide_excel_steps(prs):
    slide = new_slide(prs)
    chrome(
        slide, 1,
        "Remplissage du tableau, pas à pas",
        "Trois états successifs sur la même ligne. Le flux écrit ; la personne décide.",
        5,
        "Cycle de vie d’une ligne",
    )
    cols = [1.35, 2.55, 1.35, 2.55, 3.20]
    headers = ["id", "société", "étape", "statut", "dernier_evenement"]

    stages = [
        ("1 · Avant envoi", [
            headers,
            ["L01", "Atelier des Cimes", "mail1", "pret", "—"],
            ["L02", "Atelier des Mesures", "mail2", "pret", "—"],
            ["L03", "Menuiserie du Canal", "mail3", "pret", "—"],
        ], "Une personne pose étape + pret."),
        ("2 · Après le flux d’envoi", [
            headers,
            ["L01", "Atelier des Cimes", "mail1", "mail_1_envoye", "envoi mail1"],
            ["L02", "Atelier des Mesures", "mail2", "mail_2_envoye", "envoi mail2"],
            ["L03", "Menuiserie du Canal", "mail3", "mail_3_envoye", "envoi mail3"],
        ], "Le flux écrit statut, date et événement."),
        ("3 · Après une réponse", [
            headers,
            ["L01", "Atelier des Cimes", "mail1", "réponse à lire", "envoi mail1 · reponse"],
            ["L02", "Atelier des Mesures", "mail2", "mail_2_envoye", "envoi mail2"],
            ["L03", "Menuiserie du Canal", "mail3", "mail_3_envoye", "envoi mail3"],
        ], "Noter les retours marque la ligne. Un humain qualifie ensuite."),
    ]

    y = 1.18
    for title, rows, note in stages:
        add_text(slide, 0.58, y, 12.0, 0.28, title, font=FONT_SEMI, size=13, color=GREEN_MID)
        y += 0.30
        end = mini_table(slide, 0.58, y, 12.0, rows, cols)
        add_text(slide, 0.58, end + 0.04, 12.0, 0.26, note, size=12, color=MUTED)
        y = end + 0.34
    return slide


def slide_mail_rules(prs):
    slide = new_slide(prs)
    chrome(
        slide, 2,
        "Les trois messages",
        "Même demande de rendez-vous. Seule la première partie change.",
        6,
        "Règles d’écriture",
    )
    mails = [
        ("Mail 1", "Général", "Prénom et société.\nPas de VCA, pas d’ISO.\nPas de persona nommé.", GREEN),
        ("Mail 2", "Adapté", "Ouvre sur le certificat\ncomme hypothèse.\nNe dit pas « vous avez déjà ».", ACCENT),
        ("Mail 3", "Rappel", "Plus court.\nRappelle le sujet précédent.\nAucun fait nouveau.", GREEN_MID),
    ]
    for i, (title, tag, body, fill) in enumerate(mails):
        x = 0.58 + i * 4.15
        card(slide, x, 1.22, 3.98, 4.55)
        rect(slide, x, 1.22, 3.98, 0.90, fill, radius=4000)
        add_text(slide, x, 1.28, 3.98, 0.42, title, font=FONT_SEMI, size=20, color=CREAM_TEXT, align="center", anchor="middle")
        add_text(slide, x, 1.70, 3.98, 0.32, tag, font=FONT_MED, size=14, color=ACCENT_ON_GREEN, align="center")
        add_text(slide, x + 0.24, 2.40, 3.50, 2.80, body, size=16, color=INK, align="center")
    return slide


def slide_mail1(prs):
    slide = new_slide(prs)
    chrome(
        slide, 2,
        "Exemple · mail 1",
        "Texte fixe. Seuls le prénom et la société viennent de la ligne.",
        7,
        "Contenu type",
    )
    card(slide, 0.58, 1.22, 12.17, 4.55)
    rect(slide, 0.58, 1.22, 12.17, 0.52, GREEN, radius=4000)
    add_text(slide, 0.82, 1.22, 7.5, 0.52, "Nouveau message", font=FONT_SEMI, size=14, color=CREAM_TEXT, anchor="middle")
    add_text(slide, 8.40, 1.22, 4.05, 0.52, "Essai  ·  fictif", font=FONT_SEMI, size=13, color=ACCENT_ON_GREEN, align="right", anchor="middle")

    meta = [
        ("De", "max.salomon@ulb.be"),
        ("À", "max.salomon@ulb.be   (destiné, en test, à notre boîte)"),
        ("Objet", "Un premier échange sur la certification, pour Atelier des Cimes"),
    ]
    y = 1.90
    for label, value in meta:
        add_text(slide, 0.86, y, 1.10, 0.32, label, font=FONT_SEMI, size=12, color=MUTED, anchor="middle")
        add_text(slide, 2.05, y, 10.3, 0.32, value, size=13, color=INK, anchor="middle")
        y += 0.34

    rect(slide, 0.86, 2.95, 11.60, 0.015, HAIR)
    if LOGO.exists():
        add_picture(slide, LOGO, 0.86, 3.12, h=0.55)
    add_text(slide, 0.86, 3.78, 11.4, 0.32, "Bonjour Camille,", size=14, color=INK)
    add_text(
        slide, 0.86, 4.16, 11.4, 0.70,
        "Une certification aide une entreprise à être crue par ses propres clients.\n"
        "PME Cert accompagne cette démarche. Un administrateur prend trente minutes. Ce premier rendez-vous est offert.",
        size=13, color=INK,
    )
    pill(slide, 0.86, 5.00, 3.35, 0.40, "Accéder au site de PME Cert", GREEN, CREAM_TEXT, size=12)
    add_text(slide, 4.40, 5.00, 7.5, 0.40, "→  https://pme-cert.be/contact/", size=12, color=MUTED, anchor="middle")
    return slide


def slide_mail2(prs):
    slide = new_slide(prs)
    chrome(
        slide, 2,
        "Exemple · mail 2",
        "Les variables viennent de la ligne. La phrase reste une ouverture.",
        8,
        "Personnalisation contrôlée",
    )
    card(slide, 0.58, 1.22, 7.55, 4.55)
    rect(slide, 0.58, 1.22, 7.55, 0.52, ACCENT, radius=4000)
    add_text(slide, 0.82, 1.22, 7.1, 0.52, "À propos de ISO 9001, pour Atelier des Mesures", font=FONT_SEMI, size=13, color=CREAM_TEXT, anchor="middle")
    add_text(slide, 0.82, 1.95, 7.05, 0.32, "Bonjour Inès,", size=14, color=INK)
    add_text(
        slide, 0.82, 2.40, 7.05, 1.55,
        "Pour une activité comme celle de Atelier des Mesures, le certificat ISO 9001 est souvent demandé par les donneurs d’ordre. PME Cert peut en présenter le cadre, sans présumer de votre situation.\n\nUn administrateur prend trente minutes. Ce premier rendez-vous est offert.",
        size=13, color=INK,
    )
    pill(slide, 0.82, 4.20, 3.35, 0.40, "Accéder au site de PME Cert", GREEN, CREAM_TEXT, size=12)
    add_text(slide, 0.82, 4.80, 7.05, 0.50, "Mail 3 : rappel court sur le même certificat et la même société.", size=13, color=MUTED)

    card(slide, 8.35, 1.22, 4.40, 4.55, fill=ACCENT_SOFT)
    add_text(slide, 8.55, 1.42, 4.00, 0.32, "VARIABLES LUES", font=FONT_SEMI, size=12, color=ACCENT)
    vars_ = [
        ("{prenom}", "Inès"),
        ("{societe}", "Atelier des Mesures"),
        ("{certificat}", "ISO 9001"),
        ("{etape}", "mail2"),
    ]
    for i, (token, value) in enumerate(vars_):
        y = 1.95 + i * 0.72
        add_text(slide, 8.55, y, 4.00, 0.26, token, font=FONT_SEMI, size=13, color=GREEN)
        add_text(slide, 8.55, y + 0.28, 4.00, 0.28, value, size=14, color=INK)
    add_text(
        slide, 8.55, 4.90, 4.00, 0.55,
        "Interdit : inventer un appel d’offres, un certificat en cours, ou un autre organisme.",
        size=12, color=ACCENT,
    )
    return slide


def slide_flow_send(prs):
    slide = new_slide(prs)
    chrome(
        slide, 3,
        "Flux d’envoi",
        "Manuel → lignes pret → e-mail → mise à jour Excel.",
        9,
        "Envoyer les lignes prêtes",
    )
    shot = SHOTS / "flow-envoyer-crop.png"
    if not shot.exists():
        shot = SHOTS / "flow-envoyer.png"
    if shot.exists():
        # Square-ish crop of the designer cards; keep under the takeaway bar.
        add_picture(slide, shot, 0.58, 1.18, h=4.50)
    steps = [
        ("1", "Déclenchement manuel", "Tester / Exécuter"),
        ("2", "Lister les lignes", "filtre : statut eq 'pret'"),
        ("3", "Pour chaque ligne", "compose le bon mail"),
        ("4", "Mettre à jour", "statut + date + événement"),
    ]
    card(slide, 9.15, 1.22, 3.60, 4.55)
    add_text(slide, 9.35, 1.40, 3.20, 0.30, "LECTURE DU FLUX", font=FONT_SEMI, size=12, color=ACCENT)
    for i, (number, title, body) in enumerate(steps):
        y = 1.90 + i * 0.90
        rect(slide, 9.35, y, 0.42, 0.42, GREEN, radius=8000)
        add_text(slide, 9.35, y, 0.42, 0.42, number, font=FONT_SEMI, size=14, color=CREAM_TEXT, align="center", anchor="middle", margin=0)
        add_text(slide, 9.90, y - 0.02, 2.60, 0.28, title, font=FONT_SEMI, size=13, color=GREEN)
        add_text(slide, 9.90, y + 0.28, 2.60, 0.40, body, size=12, color=INK)
    return slide


def slide_flow_reply(prs):
    slide = new_slide(prs)
    chrome(
        slide, 3,
        "Flux des retours",
        "Signal attendu : la réponse. La lecture (Lu / Read) est une exception rare.",
        10,
        "Noter les retours",
    )
    steps = [
        ("Déclencheur", "À l’arrivée d’un nouvel e-mail (boîte ULB)"),
        ("Filtre", "Le sujet contient le nom d’une société du registre"),
        ("Lecture Excel", "Liste les lignes de suivi.xlsx"),
        ("Mise à jour", "Si société trouvée : statut ou dernier_evenement"),
    ]
    for i, (title, body) in enumerate(steps):
        y = 1.22 + i * 1.05
        rect(slide, 0.58, y, 0.70, 0.85, GREEN if i % 2 == 0 else ACCENT, radius=5000)
        add_text(slide, 0.58, y, 0.70, 0.85, f"{i+1:02d}", font=FONT_SEMI, size=18, color=CREAM_TEXT, align="center", anchor="middle")
        card(slide, 1.50, y, 7.40, 0.85)
        add_text(slide, 1.70, y + 0.10, 7.00, 0.30, title, font=FONT_SEMI, size=15, color=GREEN)
        add_text(slide, 1.70, y + 0.42, 7.00, 0.32, body, size=13, color=INK)

    card(slide, 9.15, 1.22, 3.60, 4.55)
    add_text(slide, 9.35, 1.40, 3.20, 0.28, "SIGNAL ATTENDU", font=FONT_SEMI, size=11, color=GREEN)
    pill(slide, 9.35, 1.78, 3.20, 0.36, "RE:  →  réponse à lire", GREEN, CREAM_TEXT, size=12)
    add_text(
        slide, 9.35, 2.28, 3.20, 0.70,
        "C’est le seul retour sur lequel on s’appuie pour avancer.",
        size=13, color=INK,
    )

    rect(slide, 9.35, 3.15, 3.20, 0.015, HAIR)
    add_text(slide, 9.35, 3.30, 3.20, 0.28, "EXCEPTION", font=FONT_SEMI, size=11, color=ACCENT)
    add_text(
        slide, 9.35, 3.65, 3.20, 1.80,
        "Lu : / Read : n’apparaissent que si le destinataire renvoie un accusé de lecture. Gmail et la plupart des boîtes ne le font pas. On ne l’attend pas ; ce n’est pas un indicateur.",
        size=13, color=INK,
    )
    return slide


def slide_gap(prs):
    slide = new_slide(prs)
    chrome(
        slide, 4,
        "Test vs production",
        "L’essai prouve le chemin. La production se branche sur l’existant PME Cert.",
        11,
        "Écarts à traiter",
    )
    # Left: works
    card(slide, 0.58, 1.22, 6.00, 4.55)
    rect(slide, 0.58, 1.22, 6.00, 0.58, GREEN, radius=4000)
    add_text(slide, 0.58, 1.22, 6.00, 0.58, "Déjà prouvé en test", font=FONT_SEMI, size=16, color=CREAM_TEXT, align="center", anchor="middle")
    done = [
        "Envoi Outlook depuis un compte organisation",
        "Trois variantes de message selon l’étape",
        "Mise à jour Excel après envoi",
        "Marquage automatique d’une réponse",
        "Aucun client réel contacté",
    ]
    for i, item in enumerate(done):
        y = 2.05 + i * 0.65
        rect(slide, 0.82, y + 0.10, 0.16, 0.16, GREEN_MID, radius=3000)
        add_text(slide, 1.15, y, 5.15, 0.50, item, size=14, color=INK, anchor="middle")

    # Right: missing
    card(slide, 6.80, 1.22, 5.95, 4.55)
    rect(slide, 6.80, 1.22, 5.95, 0.58, ACCENT, radius=4000)
    add_text(slide, 6.80, 1.22, 5.95, 0.58, "À brancher pour la production", font=FONT_SEMI, size=16, color=CREAM_TEXT, align="center", anchor="middle")
    missing = [
        "Boîte et OneDrive PME Cert (pas ULB)",
        "Lire / écrire Airtable plutôt que dupliquer l’ERP",
        "Délai de relance + file d’attente",
        "Qualification humaine formalisée",
        "Clic / RDV web → registre (API ou webhook)",
    ]
    for i, item in enumerate(missing):
        y = 2.05 + i * 0.65
        rect(slide, 7.04, y + 0.10, 0.16, 0.16, ACCENT, radius=3000)
        add_text(slide, 7.37, y, 5.10, 0.50, item, size=14, color=INK, anchor="middle")
    return slide


def slide_next(prs):
    slide = new_slide(prs)
    chrome(
        slide, 4,
        "Suite proposée",
        "Garder Excel pour l’essai. Viser Airtable dès qu’on touche la production.",
        12,
        "Prochaines décisions",
    )
    points = [
        ("01", "Valider le ton", "Relire les trois mails avec PME Cert. Ajuster le texte, pas l’architecture."),
        ("02", "Cadrer Airtable", "Repérer tables et champs déjà présents. Pas de second registre parallèle."),
        ("03", "Compte d’envoi", "Passer de la boîte ULB à une boîte PME Cert, avec les mêmes connecteurs."),
        ("04", "Relance", "Fixer le délai (proposition : 4 jours ouvrés) et qui pose le statut pret."),
    ]
    for i, (number, title, body) in enumerate(points):
        x = 0.58 + (i % 2) * 6.30
        y = 1.22 + (i // 2) * 2.28
        card(slide, x, y, 6.10, 2.10)
        add_text(slide, x + 0.22, y + 0.28, 0.70, 0.36, number, font=FONT_SEMI, size=16, color=ACCENT)
        add_text(slide, x + 1.00, y + 0.28, 4.8, 0.36, title, font=FONT_SEMI, size=18, color=GREEN, anchor="middle")
        add_text(slide, x + 0.22, y + 0.90, 5.66, 0.90, body, size=15, color=INK)
    return slide


def build() -> Presentation:
    prs = Presentation()
    prs.slide_width = Emu(12192000)
    prs.slide_height = Emu(6858000)
    slide_cover(prs)
    slide_scope(prs)
    slide_architecture(prs)
    slide_columns(prs)
    slide_excel_steps(prs)
    slide_mail_rules(prs)
    slide_mail1(prs)
    slide_mail2(prs)
    slide_flow_send(prs)
    slide_flow_reply(prs)
    slide_gap(prs)
    slide_next(prs)
    return prs


if __name__ == "__main__":
    presentation = build()
    presentation.save(OUT)
    print(f"Wrote {OUT} · {len(presentation.slides)} slides")
