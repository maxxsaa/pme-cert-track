#!/usr/bin/env python3
"""Génère la présentation stratégique PME Cert (13 slides, 16:9).

Relancer depuis la racine : .venv/bin/python scripts/build_deck.py
Le fichier produit va dans archive/, sans toucher Slides-Programme.pptx.
"""

from __future__ import annotations

from pathlib import Path

from lxml import etree
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Emu, Inches, Pt

SLIDE_W = 13.333333
SLIDE_H = 7.5
OUT = Path(__file__).resolve().parents[1] / "archive" / "PME-Cert-prospection.pptx"

FONT = "Onest"
FONT_MED = "Onest Medium"
FONT_SEMI = "Onest SemiBold"


def rgb(value: str) -> RGBColor:
    value = value.lstrip("#")
    return RGBColor(int(value[0:2], 16), int(value[2:4], 16), int(value[4:6], 16))


GREEN = rgb("106024")
GREEN_MID = rgb("218039")
PEACH = rgb("FFBC7D")
PEACH_DEEP = rgb("C47B3A")
INK = rgb("232323")
MUTED = rgb("5C675F")
BG = rgb("F7F7F5")
WHITE = rgb("FFFFFF")
SOFT = rgb("E7F3EA")
SOFT_PEACH = rgb("FFF3E6")
HAIR = rgb("DCE3DC")
NAV_OFF = rgb("C9DCCB")
CREAM_TEXT = rgb("F7F7F5")
CHIP_INK = rgb("1C3D24")

CHAPTERS = ["Contexte", "Cibles", "Parcours", "Système", "Pilotage"]
ALIGN = {"left": PP_ALIGN.LEFT, "center": PP_ALIGN.CENTER, "right": PP_ALIGN.RIGHT}
ANCHOR = {"top": "t", "middle": "ctr", "bottom": "b"}


def apply_run(run, name, size, bold, color):
    run.font.name = name
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.italic = False
    run.font.color.rgb = color
    r_pr = run._r.get_or_add_rPr()
    r_pr.set("lang", "fr-FR")
    r_pr.set("dirty", "0")
    for tag in ("a:latin", "a:ea", "a:cs"):
        node = r_pr.find(qn(tag))
        if node is None:
            node = etree.SubElement(r_pr, qn(tag))
        node.set("typeface", name)


def set_radius(shape, value: int) -> None:
    geom = shape._element.spPr.find(qn("a:prstGeom"))
    if geom is None:
        return
    av = geom.find(qn("a:avLst"))
    if av is None:
        av = etree.SubElement(geom, qn("a:avLst"))
    for child in list(av):
        av.remove(child)
    gd = etree.SubElement(av, qn("a:gd"))
    gd.set("name", "adj")
    gd.set("fmla", f"val {value}")


def rect(slide, x, y, w, h, fill, radius=None, line=None, line_pt=0.75, shape=MSO_SHAPE.RECTANGLE):
    kind = MSO_SHAPE.ROUNDED_RECTANGLE if radius is not None else shape
    box = slide.shapes.add_shape(kind, Inches(x), Inches(y), Inches(w), Inches(h))
    box.fill.solid()
    box.fill.fore_color.rgb = fill
    if line is None:
        box.line.fill.background()
    else:
        box.line.color.rgb = line
        box.line.width = Pt(line_pt)
    if radius is not None:
        set_radius(box, radius)
    return box


def add_text(slide, x, y, w, h, content, font=FONT, size=13, bold=False, color=INK,
             align="left", anchor="top", margin=0.02):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    frame = box.text_frame
    frame.word_wrap = True
    frame.auto_size = None
    inset = Inches(margin)
    frame.margin_left = inset
    frame.margin_right = inset
    frame.margin_top = Inches(0.01)
    frame.margin_bottom = Inches(0.01)
    body = frame._txBody.find(qn("a:bodyPr"))
    body.set("anchor", ANCHOR[anchor])

    if isinstance(content, str):
        blocks = [{"text": content}]
    else:
        blocks = []
        for item in content:
            blocks.append(item if isinstance(item, dict) else {"text": item})

    for index, block in enumerate(blocks):
        paragraph = frame.paragraphs[0] if index == 0 else frame.add_paragraph()
        paragraph.alignment = ALIGN[block.get("align", align)]
        paragraph.space_before = Pt(block.get("before", 0))
        paragraph.space_after = Pt(block.get("after", 0))
        if block.get("spacing"):
            paragraph.line_spacing = block["spacing"]
        run = paragraph.add_run()
        run.text = block.get("text", "")
        apply_run(
            run,
            block.get("font", font),
            block.get("size", size),
            block.get("bold", bold),
            block.get("color", color),
        )
    return box


def new_slide(prs):
    layout = next(layout for layout in prs.slide_layouts if layout.name == "Blank")
    slide = prs.slides.add_slide(layout)
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = BG
    return slide


def add_header(slide, active: int) -> None:
    rect(slide, 0, 0, SLIDE_W, 0.46, GREEN)
    add_text(
        slide, 0.58, 0.08, 5.4, 0.30,
        "PME CERT   ·   PROSPECTION",
        font=FONT_MED, size=11, color=CREAM_TEXT, anchor="middle",
    )
    widths = [1.08, 0.82, 1.02, 0.96, 1.02]
    gap = 0.08
    x = SLIDE_W - 0.50 - sum(widths) - gap * (len(widths) - 1)
    for index, (name, width) in enumerate(zip(CHAPTERS, widths)):
        add_text(
            slide, x, 0.08, width, 0.30, name,
            font=FONT_SEMI if index == active else FONT,
            size=12,
            color=PEACH if index == active else NAV_OFF,
            align="right",
            anchor="middle",
        )
        x += width + gap


def add_title(slide, text: str) -> None:
    rect(slide, 0.58, 0.66, 0.08, 0.30, GREEN_MID, radius=8000)
    add_text(
        slide, 0.80, 0.56, 12.0, 0.48, text,
        font=FONT_SEMI, size=24, color=GREEN, anchor="middle",
    )


def add_takeaway(slide, text: str, y=6.02, h=0.50) -> None:
    rect(slide, 0.58, y, 12.17, h, GREEN, radius=5000)
    rect(slide, 0.72, y + 0.10, 1.28, 0.30, PEACH, radius=18000)
    add_text(
        slide, 0.72, y + 0.10, 1.28, 0.30, "À RETENIR",
        font=FONT_SEMI, size=9, color=GREEN, align="center", anchor="middle", margin=0.0,
    )
    add_text(
        slide, 2.12, y + 0.04, 10.45, h - 0.08, text,
        font=FONT, size=13, color=CREAM_TEXT, anchor="middle", margin=0.04,
    )


def add_footer(slide, page: int, note: str) -> None:
    add_text(slide, 0.58, 6.60, 10.35, 0.32, note, size=10, color=MUTED, anchor="middle")
    add_text(
        slide, 11.05, 6.60, 1.70, 0.32, f"{page:02d}   /   13",
        font=FONT_MED, size=11, color=MUTED, align="right", anchor="middle",
    )


def chrome(slide, active, title, takeaway, page, note):
    add_header(slide, active)
    add_title(slide, title)
    add_takeaway(slide, takeaway)
    add_footer(slide, page, note)


def card(slide, x, y, w, h, fill=WHITE, radius=7000):
    return rect(slide, x, y, w, h, fill, radius=radius, line=HAIR, line_pt=0.75)


def pill(slide, x, y, w, h, text, fill, color, size=11, font=FONT_SEMI):
    rect(slide, x, y, w, h, fill, radius=20000)
    add_text(slide, x, y, w, h, text, font=font, size=size, color=color, align="center", anchor="middle", margin=0.04)


def quote(text: str) -> str:
    return f"«\u202f{text}\u202f»"


# ---------------------------------------------------------------------------
# Slides
# ---------------------------------------------------------------------------

def slide_cover(prs):
    slide = new_slide(prs)
    rect(slide, 8.55, 0, 0.075, SLIDE_H, GREEN_MID)
    rect(slide, 8.625, 0, SLIDE_W - 8.625, SLIDE_H, WHITE)

    add_text(
        slide, 0.58, 0.42, 7.6, 0.32,
        "PME CERT    ·    STRATÉGIE COMMERCIALE",
        font=FONT_SEMI, size=13, color=GREEN_MID, anchor="middle",
    )
    add_text(
        slide, 0.58, 1.00, 7.7, 1.70,
        [
            {"text": "Automatisation intelligente", "size": 34, "after": 0},
            {"text": "de la prospection commerciale", "size": 34},
        ],
        font=FONT_SEMI, color=GREEN, anchor="top",
    )
    add_text(
        slide, 0.58, 2.82, 7.7, 0.72,
        [
            {"text": "De la segmentation des prospects à la conversion,", "size": 16, "after": 2},
            {"text": "grâce à la personnalisation et à l’IA.", "size": 16},
        ],
        color=INK, anchor="top",
    )

    ambitions = [
        ("01", "Identifier les prospects au plus fort potentiel"),
        ("02", "Automatiser une approche personnalisée et pertinente"),
        ("03", "Mesurer et optimiser chaque étape"),
    ]
    y = 3.68
    for number, label in ambitions:
        rect(slide, 0.58, y, 0.48, 0.40, SOFT, radius=8000)
        add_text(slide, 0.58, y, 0.48, 0.40, number, font=FONT_SEMI, size=12, color=GREEN, align="center", anchor="middle", margin=0)
        add_text(slide, 1.20, y, 6.9, 0.40, label, font=FONT_MED, size=15, color=INK, anchor="middle")
        y += 0.52

    add_text(slide, 0.58, 5.40, 7.5, 0.26, "LE FIL ROUGE", font=FONT_SEMI, size=11, color=GREEN_MID, anchor="middle")
    steps = [("Données", False), ("Personas", False), ("Message", False), ("Conversion", True)]
    x = 0.58
    for index, (label, strong) in enumerate(steps):
        width = 1.62
        rect(slide, x, 5.78, width, 0.62, GREEN if strong else WHITE, radius=6000, line=None if strong else HAIR)
        add_text(
            slide, x, 5.78, width, 0.62, label,
            font=FONT_SEMI, size=13, color=CREAM_TEXT if strong else GREEN,
            align="center", anchor="middle",
        )
        x += width
        if index < len(steps) - 1:
            rect(slide, x + 0.08, 6.04, 0.16, 0.10, PEACH, shape=MSO_SHAPE.RIGHT_ARROW)
            x += 0.32

    meta = [
        ("PUBLIC", "Management et équipe commerciale"),
        ("DATE", "Novembre 2026"),
        ("STATUT", "Vision stratégique, à valider"),
        ("OFFRE", "VCA · ISO 9001 · 14001 · 27001"),
    ]
    add_text(
        slide, 8.95, 0.48, 3.95, 0.28,
        "LA QUESTION",
        font=FONT_SEMI, size=12, color=GREEN_MID, anchor="middle",
    )
    add_text(
        slide, 8.95, 0.84, 3.95, 1.35,
        "Comment transformer la base de leads en un processus personnalisé, automatisé et mesurable ?",
        font=FONT_SEMI, size=18, color=GREEN,
    )
    y = 2.40
    for label, value in meta:
        add_text(slide, 8.95, y, 3.95, 0.24, label, font=FONT_SEMI, size=11, color=GREEN_MID)
        add_text(slide, 8.95, y + 0.24, 3.95, 0.36, value, font=FONT_MED, size=15, color=INK)
        y += 0.78

    rect(slide, 8.95, 5.78, 3.95, 1.20, PEACH, radius=6000)
    add_text(
        slide, 9.12, 5.90, 3.62, 0.96,
        "Aucun résultat commercial n’est inventé. Personas, délais et outils sont des propositions à valider.",
        size=13, color=INK, anchor="middle",
    )
    return slide


def slide_offer(prs):
    slide = new_slide(prs)
    chrome(
        slide, 0,
        "On ne vend pas un certificat, on répond à un besoin",
        "Le discours part du besoin du client, pas du nom de la norme.",
        2,
        "Faits : pme-cert.be et informations publiques (Belac 306-QMS). Les motifs d’achat sont des hypothèses.",
    )
    certs = [
        ("VCA", "Sécurité au travail, prévention des accidents, conditions de travail. VCA*, VCA** et VCA pétrochimie."),
        ("ISO 9001", "Structurer les processus, gagner en efficacité et renforcer la crédibilité auprès des clients."),
        ("ISO 14001", "Réduire l’impact écologique tout en maintenant la performance et les exigences légales."),
        ("ISO 27001", "Protéger les informations sensibles et maîtriser les risques liés à la sécurité de l’information."),
    ]
    gap = 0.14
    width = (12.17 - 3 * gap) / 4
    x = 0.58
    for name, body in certs:
        card(slide, x, 1.20, width, 1.78)
        rect(slide, x, 1.20, width, 0.07, GREEN_MID)
        add_text(slide, x + 0.14, 1.34, width - 0.28, 0.32, name, font=FONT_SEMI, size=16, color=GREEN)
        add_text(slide, x + 0.14, 1.68, width - 0.28, 1.16, body, size=12, color=INK)
        x += width + gap

    add_text(slide, 0.58, 3.10, 8, 0.26, "CE QUE LE CLIENT CHERCHE VRAIMENT", font=FONT_SEMI, size=11, color=GREEN_MID)
    needs = [
        "Exigence d’un donneur d’ordre",
        "Accès à de nouveaux marchés",
        "Crédibilité commerciale",
        "Processus internes",
        "Contrainte réglementaire",
    ]
    width = (12.17 - 4 * gap) / 5
    x = 0.58
    for need in needs:
        card(slide, x, 3.40, width, 0.70, fill=SOFT, radius=6000)
        add_text(slide, x + 0.08, 3.40, width - 0.16, 0.70, need, font=FONT_MED, size=12, color=GREEN, align="center", anchor="middle")
        x += width + gap

    card(slide, 0.58, 4.22, 12.17, 0.46, fill=SOFT)
    add_text(
        slide, 0.74, 4.22, 11.85, 0.46,
        "Proposition de valeur  ·  Accompagnement personnalisé, réactif et flexible. Auditeurs spécialisés par secteur.",
        font=FONT_MED, size=13, color=GREEN, anchor="middle",
    )
    card(slide, 0.58, 4.80, 12.17, 1.06)
    proofs = [
        ("Depuis 2005", "Actif en Belgique"),
        ("Belac 306-QMS", "Organisme accrédité"),
        ("+ de 200 clients", "Chiffre publié"),
        ("15 auditeurs", "Chiffre publié"),
    ]
    slot = 12.17 / 4
    for index, (title, caption) in enumerate(proofs):
        px = 0.58 + index * slot
        add_text(slide, px + 0.12, 4.90, slot - 0.2, 0.36, title, font=FONT_SEMI, size=16, color=GREEN, align="center")
        add_text(slide, px + 0.12, 5.28, slot - 0.2, 0.36, caption, size=12, color=MUTED, align="center")
    return slide


def slide_segmentation(prs):
    slide = new_slide(prs)
    chrome(
        slide, 1,
        "Secteur, fonction et besoin déterminent le discours",
        "La combinaison des trois dimensions oriente le message. Le besoin reste une hypothèse.",
        3,
        "Critères disponibles ou déductibles de la base. Ils ne prouvent pas le besoin réel.",
    )
    columns = [
        ("A", "Secteur d’activité", [
            "Construction et génie civil",
            "Électricité, HVAC, techniques",
            "Industrie et production",
            "Transport et logistique",
            "Services informatiques",
        ]),
        ("B", "Fonction du contact", [
            "CEO / dirigeant",
            "Responsable QHSE / HSE",
            "Quality manager",
            "Operations manager",
            "Achats / procurement",
        ]),
        ("C", "Besoin potentiel", [
            "Exigence d’un donneur d’ordre",
            "Accès à de nouveaux marchés",
            "Qualité et processus",
            "Renforcement de la sécurité",
            "Renouvellement ou changement",
        ]),
    ]
    gap = 0.16
    width = (12.17 - 2 * gap) / 3
    x = 0.58
    for letter, title, items in columns:
        card(slide, x, 1.22, width, 4.62)
        rect(slide, x, 1.22, width, 0.78, GREEN, radius=5000)
        add_text(slide, x + 0.18, 1.30, 0.42, 0.60, letter, font=FONT_SEMI, size=22, color=PEACH, anchor="middle")
        add_text(slide, x + 0.62, 1.32, width - 0.80, 0.58, title, font=FONT_SEMI, size=16, color=CREAM_TEXT, anchor="middle")
        iy = 2.20
        for item in items:
            rect(slide, x + 0.22, iy + 0.08, 0.10, 0.10, GREEN_MID, radius=4000)
            add_text(slide, x + 0.46, iy, width - 0.68, 0.42, item, font=FONT_MED, size=14, color=INK, anchor="middle")
            iy += 0.58
        x += width + gap
    return slide


def slide_personas(prs):
    slide = new_slide(prs)
    chrome(
        slide, 1,
        "Trois profils prioritaires, à valider avec l’équipe",
        "Hypothèses de départ. Aucun de ces profils n’est un client déjà démontré.",
        4,
        "Noms fictifs. Motivations, freins et déclencheurs sont à confirmer par PME Cert.",
    )
    people = [
        ("LM", "Laurent M.", "CEO · construction, électricité, HVAC", "VCA", [
            ("Objectif", "Accéder aux chantiers des grands donneurs d’ordre."),
            ("Frein", "Sans VCA, certains sites et contrats restent fermés."),
            ("Déclencheur", "Nouveau contrat, appel d’offres, exigence client."),
            ("Angle", "Ne pas laisser une certification fermer une opportunité."),
        ]),
        ("NK", "Nadia K.", "Qualité ou opérations · industrie", "ISO 9001", [
            ("Objectif", "Structurer les processus et rassurer les clients."),
            ("Frein", "L’organisation actuelle ne suit pas les exigences."),
            ("Déclencheur", "Croissance, nouveau client, appel d’offres."),
            ("Angle", "Faire du système qualité un avantage concurrentiel."),
        ]),
        ("OP", "Olivier P.", "Dirigeant ou QHSE · PME en croissance", "VCA + ISO", [
            ("Objectif", "Couvrir plusieurs exigences sans s’y perdre."),
            ("Frein", "Le temps manque et les normes se cumulent."),
            ("Déclencheur", "Croissance ou demandes simultanées de clients."),
            ("Angle", "Un partenaire qui comprend l’enjeu et reste souple."),
        ]),
    ]
    gap = 0.16
    width = (12.17 - 2 * gap) / 3
    x = 0.58
    for initials, name, role, cert, fields in people:
        card(slide, x, 1.22, width, 4.62)
        rect(slide, x + 0.16, 1.38, 0.48, 0.48, SOFT, shape=MSO_SHAPE.OVAL)
        add_text(slide, x + 0.16, 1.38, 0.48, 0.48, initials, font=FONT_SEMI, size=12, color=GREEN, align="center", anchor="middle", margin=0)
        add_text(slide, x + 0.74, 1.36, width - 0.92, 0.28, name, font=FONT_SEMI, size=15, color=GREEN)
        add_text(slide, x + 0.74, 1.62, 0.70, 0.24, "Fictif", font=FONT_SEMI, size=10, color=PEACH_DEEP)
        add_text(slide, x + 0.16, 1.98, width - 0.32, 0.40, role, size=12, color=MUTED)
        pill(slide, x + 0.16, 2.42, 1.35, 0.30, cert, GREEN, CREAM_TEXT, size=11)
        fy = 2.88
        for label, value in fields:
            add_text(slide, x + 0.16, fy, width - 0.32, 0.20, label.upper(), font=FONT_SEMI, size=10, color=GREEN_MID)
            add_text(slide, x + 0.16, fy + 0.18, width - 0.32, 0.42, value, size=12, color=INK)
            fy += 0.70
        x += width + gap
    return slide


def slide_message(prs):
    slide = new_slide(prs)
    chrome(
        slide, 2,
        "La donnée devient un message, sans rien inventer",
        "On personnalise à partir de faits connus. L’IA ne devine pas la situation réelle.",
        5,
        "Exemple de formulation, pas un e-mail validé par PME Cert.",
    )
    steps = [
        ("1", "Données", "Nom, entreprise, secteur, fonction, e-mail, LinkedIn"),
        ("2", "Classification", "Secteur et persona correspondant"),
        ("3", "Hypothèse", "Certification la plus pertinente"),
        ("4", "Génération", "Accroche, arguments, appel à l’action"),
        ("5", "Envoi", "Message adapté au profil"),
    ]
    gap = 0.12
    width = (12.17 - 4 * gap) / 5
    x = 0.58
    for number, title, body in steps:
        card(slide, x, 1.22, width, 1.72)
        rect(slide, x + 0.14, 1.36, 0.34, 0.34, GREEN, shape=MSO_SHAPE.OVAL)
        add_text(slide, x + 0.14, 1.36, 0.34, 0.34, number, font=FONT_SEMI, size=12, color=CREAM_TEXT, align="center", anchor="middle", margin=0)
        add_text(slide, x + 0.54, 1.36, width - 0.68, 0.34, title, font=FONT_SEMI, size=13, color=GREEN, anchor="middle")
        add_text(slide, x + 0.14, 1.82, width - 0.28, 0.95, body, size=12, color=INK)
        x += width + gap

    card(slide, 0.58, 3.12, 5.95, 2.72, fill=rgb("F1F2F0"))
    add_text(slide, 0.78, 3.26, 5.55, 0.28, "E-MAIL GÉNÉRIQUE", font=FONT_SEMI, size=12, color=MUTED)
    add_text(
        slide, 0.78, 3.64, 5.55, 1.95,
        quote("PME Cert propose des certifications ISO et VCA. Souhaitez-vous en savoir plus ?"),
        size=15, color=INK, anchor="middle",
    )
    card(slide, 6.70, 3.12, 6.05, 2.72, fill=SOFT, radius=7000)
    add_text(slide, 6.90, 3.26, 5.65, 0.28, "E-MAIL PERSONNALISÉ", font=FONT_SEMI, size=12, color=GREEN)
    add_text(
        slide, 6.90, 3.62, 5.65, 2.00,
        quote("Entreprise d’installations techniques, vous pouvez avoir à répondre à des exigences VCA de donneurs d’ordre. Nous accompagnons les PME dans cette démarche."),
        size=15, color=INK, anchor="middle",
    )
    return slide


def slide_funnel(prs):
    slide = new_slide(prs)
    chrome(
        slide, 2,
        "Chaque étape du funnel a un objectif précis",
        "L’automatisation prépare. L’humain reprend la main dès qu’une relation s’ouvre.",
        6,
        "Répartition proposée. À confirmer selon les volumes et l’organisation commerciale.",
    )
    rows = [
        ("1", "Identification", "Secteur, fonction, potentiel et persona.", "IA", GREEN, CREAM_TEXT, 3.15),
        ("2", "E-mail 1 · attention", "Éveiller un besoin possible. CTA : découvrir PME Cert.", "IA", GREEN, CREAM_TEXT, 2.90),
        ("3", "E-mail 2 · valeur", "Autre angle, bénéfices. CTA : consulter les services.", "IA", GREEN, CREAM_TEXT, 2.65),
        ("4", "E-mail 3 · action", "Proposer un échange. CTA : informations ou offre.", "IA · conditions", GREEN_MID, CREAM_TEXT, 2.40),
        ("5", "Réponse", "Lire l’intention, qualifier, transmettre au commercial.", "IA + humain", PEACH, INK, 2.15),
        ("6", "Conversion", "Échange, besoin réel, proposition, certification.", "Humain", INK, CREAM_TEXT, 1.90),
    ]
    top = 1.22
    row_h = 0.70
    gap = 0.08
    for index, (number, title, body, chip, fill, chip_color, bar_w) in enumerate(rows):
        y = top + index * (row_h + gap)
        bar_x = 0.58 + (3.15 - bar_w) / 2
        rect(slide, bar_x, y, bar_w, row_h, fill, radius=5000)
        add_text(slide, bar_x, y, bar_w, row_h, number, font=FONT_SEMI, size=18, color=CREAM_TEXT if fill != PEACH else INK, align="center", anchor="middle")
        add_text(slide, 3.95, y + 0.04, 5.55, 0.32, title, font=FONT_SEMI, size=14, color=GREEN, anchor="middle")
        add_text(slide, 3.95, y + 0.34, 5.55, 0.32, body, size=12, color=INK, anchor="middle")
        chip_w = 1.70
        pill(slide, 12.75 - chip_w, y + 0.18, chip_w, 0.34, chip, fill, chip_color, size=11)
    return slide


def slide_sequence(prs):
    slide = new_slide(prs)
    chrome(
        slide, 2,
        "Une séquence VCA en trois temps, puis on s’arrête",
        "Réponse, demande d’offre ou opposition : la séquence s’arrête ou s’adapte.",
        7,
        "Persona 1, dirigeant construction. Délais indicatifs, à tester.",
    )
    rect(slide, 1.55, 1.48, 10.20, 0.035, rgb("D5E0D6"))
    emails = [
        ("J0", "Attirer l’attention", "Exigences VCA de certains donneurs d’ordre.", quote("Votre entreprise est-elle prête à répondre aux exigences VCA de certains donneurs d’ordre ?"), "CTA · découvrir PME Cert"),
        ("J+4 à J+5", "Apporter de la valeur", "Chantiers accessibles et sécurité.", quote("La certification VCA : un atout pour accéder à certains chantiers et renforcer la sécurité."), "CTA · consulter les services"),
        ("J+9 à J+12", "Déclencher l’action", "Accompagnement et échange concret.", quote("Vous envisagez une certification VCA ? Échangeons sur les besoins de votre entreprise."), "CTA · informations ou offre"),
    ]
    gap = 0.16
    width = (12.17 - 2 * gap) / 3
    x = 0.58
    for when, goal, angle, hook, cta in emails:
        rect(slide, x + width / 2 - 0.11, 1.38, 0.22, 0.22, GREEN, shape=MSO_SHAPE.OVAL)
        card(slide, x, 1.78, width, 4.06)
        add_text(slide, x + 0.16, 1.90, width - 0.32, 0.26, when, font=FONT_SEMI, size=14, color=PEACH_DEEP)
        add_text(slide, x + 0.16, 2.18, width - 0.32, 0.34, goal, font=FONT_SEMI, size=16, color=GREEN)
        add_text(slide, x + 0.16, 2.54, width - 0.32, 0.32, angle, size=13, color=MUTED)
        rect(slide, x + 0.14, 2.96, width - 0.28, 1.95, SOFT, radius=5000)
        add_text(slide, x + 0.26, 3.06, width - 0.52, 1.75, hook, font=FONT_MED, size=13, color=INK, anchor="middle")
        pill(slide, x + 0.16, 5.08, width - 0.32, 0.36, cta, GREEN, CREAM_TEXT, size=11)
        x += width + gap
    return slide


def slide_ai(prs):
    slide = new_slide(prs)
    chrome(
        slide, 3,
        "L’IA prépare, l’humain décide de la relation",
        "L’IA traite le répétitif et affine le message. Les décisions commerciales restent humaines.",
        8,
        "Niveaux proposés. Vert : IA. Pêche : avec l’humain. Sombre : humain seul.",
    )
    headers = [(0.58, 3.20, "Étape"), (3.78, 6.15, "Rôle de l’IA"), (9.93, 2.82, "Niveau")]
    rect(slide, 0.58, 1.22, 12.17, 0.42, GREEN, radius=4000)
    for x, width, label in headers:
        add_text(slide, x + 0.12, 1.22, width - 0.16, 0.42, label, font=FONT_SEMI, size=13, color=CREAM_TEXT, anchor="middle")

    rows = [
        ("Analyse des leads", "Identifier secteurs, fonctions et personas", "Élevé", SOFT, GREEN, CREAM_TEXT),
        ("Qualification", "Estimer le besoin et le potentiel commercial", "Élevé", SOFT, GREEN, CREAM_TEXT),
        ("Rédaction", "Générer des e-mails adaptés au profil", "Élevé", SOFT, GREEN, CREAM_TEXT),
        ("Personnalisation", "Adapter arguments, secteur et fonction", "Élevé", SOFT, GREEN, CREAM_TEXT),
        ("Gestion des réponses", "Repérer intérêt, objection et refus", "Moyen / élevé", SOFT_PEACH, PEACH, INK),
        ("Qualification commerciale", "Choisir les leads à transmettre", "Moyen", SOFT_PEACH, PEACH, INK),
        ("Négociation et vente", "Comprendre le besoin réel et proposer", "Humain", rgb("EEEEEC"), INK, CREAM_TEXT),
    ]
    y = 1.72
    for step, role, level, row_fill, pill_fill, pill_color in rows:
        rect(slide, 0.58, y, 12.17, 0.56, row_fill, radius=3000)
        add_text(slide, 0.70, y, 3.00, 0.56, step, font=FONT_MED, size=13, color=INK, anchor="middle")
        add_text(slide, 3.90, y, 5.70, 0.56, role, size=13, color=INK, anchor="middle")
        pill(slide, 10.15, y + 0.11, 2.35, 0.34, level, pill_fill, pill_color, size=12)
        y += 0.60
    return slide


def slide_tools(prs):
    slide = new_slide(prs)
    chrome(
        slide, 3,
        "Quatre briques, aucun outil encore retenu",
        "HubSpot est une piste de socle. Brevo reste l’alternative si l’e-mail est séparé.",
        9,
        "Pistes de réflexion. Le choix dépend des volumes, du budget et des fonctions utiles.",
    )
    tools = [
        ("01", "CRM", "HubSpot ou Pipedrive", ["Centraliser les leads", "Suivre les échanges", "Statut et opportunités"]),
        ("02", "E-mail", "Brevo ou HubSpot", ["Séquences et relances", "Statistiques d’envoi", "Désabonnements"]),
        ("03", "IA", "OpenAI", ["Attribuer un persona", "Formuler le besoin possible", "Rédiger accroche et e-mail"]),
        ("04", "Analytics", "GA4 + reporting CRM", ["Visites après le clic", "Actions et conversions", "Lecture par segment"]),
    ]
    gap = 0.14
    width = (12.17 - 3 * gap) / 4
    x = 0.58
    for number, title, tool, roles in tools:
        card(slide, x, 1.22, width, 3.55)
        add_text(slide, x + 0.16, 1.36, width - 0.32, 0.26, number, font=FONT_SEMI, size=12, color=PEACH_DEEP)
        add_text(slide, x + 0.16, 1.64, width - 0.32, 0.38, title, font=FONT_SEMI, size=18, color=GREEN)
        add_text(slide, x + 0.16, 2.08, width - 0.32, 0.50, tool, font=FONT_MED, size=13, color=INK)
        ry = 2.70
        for role in roles:
            rect(slide, x + 0.18, ry + 0.08, 0.09, 0.09, GREEN_MID, radius=3000)
            add_text(slide, x + 0.38, ry, width - 0.54, 0.40, role, size=13, color=INK, anchor="middle")
            ry += 0.48
        x += width + gap
        if number != "04":
            rect(slide, x - gap + 0.01, 2.80, gap - 0.02, 0.12, PEACH, shape=MSO_SHAPE.RIGHT_ARROW)

    card(slide, 0.58, 4.92, 12.17, 0.92, fill=SOFT)
    add_text(
        slide, 0.78, 4.92, 11.77, 0.92,
        "Les quatre briques se parlent : le CRM porte la donnée, l’IA prépare le message, l’outil d’e-mail envoie, l’analytics dit ce qui qualifie. Rien n’est sélectionné.",
        size=14, color=INK, anchor="middle",
    )
    return slide


def slide_analytics(prs):
    slide = new_slide(prs)
    chrome(
        slide, 4,
        "On mesure les opportunités qualifiées, pas les clics",
        "Le but est une opportunité commerciale qualifiée, pas un taux d’ouverture.",
        10,
        "Aucun volume réel. Le parcours ci-dessous est un schéma de lecture.",
    )
    groups = [
        ("Délivrabilité", ["Taux de délivrance", "Taux de rebond", "Plaintes spam"]),
        ("Engagement", ["Ouverture, avec prudence", "Taux de clic", "Taux de réponse"]),
        ("Résultat commercial", ["Réponses positives", "Leads qualifiés", "Échanges et demandes d’offre", "Conversion, et coût si connu"]),
    ]
    gap = 0.14
    width = (12.17 - 2 * gap) / 3
    x = 0.58
    for title, items in groups:
        card(slide, x, 1.22, width, 2.35)
        rect(slide, x, 1.22, 0.08, 2.35, GREEN_MID)
        add_text(slide, x + 0.24, 1.34, width - 0.40, 0.34, title, font=FONT_SEMI, size=15, color=GREEN)
        iy = 1.76
        for item in items:
            add_text(slide, x + 0.24, iy, width - 0.40, 0.36, item, size=13, color=INK)
            iy += 0.40
        x += width + gap

    add_text(slide, 0.58, 3.68, 8, 0.24, "PARCOURS ILLUSTRATIF  ·  SANS VOLUMES", font=FONT_SEMI, size=11, color=GREEN_MID)
    stages = ["Leads ciblés", "Délivrés", "Visites", "Réponses +", "Qualifiés", "Offres"]
    gap = 0.10
    width = (12.17 - 5 * gap) / 6
    x = 0.58
    for index, stage in enumerate(stages):
        fill = GREEN if index == len(stages) - 1 else SOFT
        color = CREAM_TEXT if index == len(stages) - 1 else GREEN
        rect(slide, x, 3.98, width, 0.58, fill, radius=5000)
        add_text(slide, x, 3.98, width, 0.58, stage, font=FONT_SEMI, size=12, color=color, align="center", anchor="middle")
        x += width + gap

    cuts = ["Persona", "Certification", "Secteur", "Fonction", "Séquence et variante"]
    add_text(slide, 0.58, 4.68, 2.05, 0.32, "Lire aussi par", font=FONT_MED, size=12, color=MUTED, anchor="middle")
    x = 2.70
    for cut in cuts:
        cw = 0.16 + len(cut) * 0.102
        pill(slide, x, 4.68, cw, 0.32, cut, WHITE, GREEN, size=11)
        x += cw + 0.08
    card(slide, 0.58, 5.14, 12.17, 0.72, fill=SOFT)
    add_text(
        slide, 0.76, 5.14, 11.82, 0.72,
        "L’ouverture se lit avec prudence. On tranche sur les réponses, les échanges et les demandes d’offre.",
        size=13, color=INK, anchor="middle",
    )
    return slide


def slide_learning(prs):
    slide = new_slide(prs)
    chrome(
        slide, 4,
        "Le système apprend des réponses réelles",
        "Chaque campagne corrige les personas, les accroches et les appels à l’action.",
        11,
        "Principe d’optimisation. Pas un résultat déjà observé.",
    )
    loop = [
        ("1", "Campagne", "La séquence part"),
        ("2", "Résultats", "KPI et réponses"),
        ("3", "Analyse", "Ce qui qualifie"),
        ("4", "Optimisation", "On ajuste"),
    ]
    gap = 0.36
    width = (12.17 - 3 * gap) / 4
    x = 0.58
    for index, (number, title, body) in enumerate(loop):
        fill = GREEN if index == 0 else WHITE
        title_color = CREAM_TEXT if index == 0 else GREEN
        body_color = rgb("D7E8DA") if index == 0 else MUTED
        rect(slide, x, 1.24, width, 1.28, fill, radius=6000, line=None if index == 0 else HAIR)
        add_text(slide, x + 0.14, 1.34, width - 0.28, 0.24, number, font=FONT_SEMI, size=12, color=PEACH if index == 0 else PEACH_DEEP)
        add_text(slide, x + 0.14, 1.58, width - 0.28, 0.40, title, font=FONT_SEMI, size=16, color=title_color)
        add_text(slide, x + 0.14, 2.02, width - 0.28, 0.32, body, size=13, color=body_color)
        if index < 3:
            rect(slide, x + width + 0.06, 1.78, 0.24, 0.16, PEACH, shape=MSO_SHAPE.RIGHT_ARROW)
        x += width + gap

    add_text(
        slide, 0.58, 2.62, 12.17, 0.30,
        "Puis on relance une campagne. Les commerciaux nourrissent l’analyse avec l’issue des échanges.",
        size=13, color=MUTED, align="center",
    )

    levers = [
        ("Tests A/B", ["Deux accroches", "Plusieurs appels à l’action", "Angle problème ou bénéfice"]),
        ("Personas", ["Secteurs qui répondent", "Fonctions les plus réceptives", "Hypothèses corrigées"]),
        ("Retour terrain", ["Issue des rendez-vous", "Objections récurrentes", "Messages et règles ajustés"]),
    ]
    gap = 0.16
    width = (12.17 - 2 * gap) / 3
    x = 0.58
    for title, items in levers:
        card(slide, x, 3.08, width, 2.76)
        add_text(slide, x + 0.18, 3.22, width - 0.36, 0.40, title, font=FONT_SEMI, size=16, color=GREEN)
        iy = 3.74
        for item_index, item in enumerate(items, start=1):
            add_text(slide, x + 0.18, iy, 0.36, 0.42, f"{item_index:02d}", font=FONT_SEMI, size=13, color=PEACH_DEEP, anchor="middle")
            add_text(slide, x + 0.54, iy, width - 0.74, 0.42, item, size=14, color=INK, anchor="middle")
            iy += 0.58
        x += width + gap
    return slide


def slide_roadmap(prs):
    slide = new_slide(prs)
    chrome(
        slide, 4,
        "Un pilote VCA, puis l’extension",
        "On ne passe à la phase suivante que lorsque le résultat de la précédente est clair.",
        12,
        "Séquencement recommandé. Les durées ne sont pas chiffrées : elles dépendront du pilote.",
    )
    phases = [
        ("1", "Analyse", ["Lire la base", "Lire les clients", "Valider les profils"], "Personas validés"),
        ("2", "Préparation", ["Segmenter", "Écrire les messages", "Choisir les outils"], "Base prête"),
        ("3", "Pilote", ["Un seul segment", "Trois e-mails", "Tenir la délivrabilité"], "Premiers signaux"),
        ("4", "Évaluation", ["Lire les KPI", "Lire les réponses", "Voir les faiblesses"], "Ajustements"),
        ("5", "Déploiement", ["Autres personas", "Automatiser", "Garder le contrôle"], "Plus large échelle"),
        ("6", "Optimisation", ["Tests A/B", "Ajuster les messages", "Tenir le funnel"], "Amélioration continue"),
    ]
    rect(slide, 0.90, 1.46, 11.50, 0.035, rgb("D5E0D6"))
    gap = 0.12
    width = (12.17 - 5 * gap) / 6
    x = 0.58
    for number, title, lines, result in phases:
        rect(slide, x + width / 2 - 0.13, 1.34, 0.26, 0.26, GREEN, shape=MSO_SHAPE.OVAL)
        add_text(slide, x + width / 2 - 0.13, 1.34, 0.26, 0.26, number, font=FONT_SEMI, size=10, color=CREAM_TEXT, align="center", anchor="middle", margin=0)
        card(slide, x, 1.74, width, 2.92)
        add_text(slide, x + 0.08, 1.86, width - 0.16, 0.36, title, font=FONT_SEMI, size=14, color=GREEN, align="center")
        iy = 2.30
        for line in lines:
            add_text(slide, x + 0.08, iy, width - 0.16, 0.36, line, size=12, color=INK, align="center")
            iy += 0.38
        pill(slide, x + 0.10, 4.16, width - 0.20, 0.36, result, SOFT, GREEN, size=10)
        x += width + gap
    card(slide, 0.58, 4.82, 12.17, 1.02, fill=PEACH, radius=6000)
    add_text(slide, 0.78, 4.92, 11.77, 0.28, "RECOMMANDATION", font=FONT_SEMI, size=11, color=GREEN)
    add_text(
        slide, 0.78, 5.20, 11.77, 0.48,
        "Commencer par un seul persona : le dirigeant construction, sur le VCA. Prouver la séquence, puis étendre.",
        font=FONT_MED, size=15, color=INK,
    )
    return slide


def slide_guardrails(prs):
    slide = new_slide(prs)
    add_header(slide, 4)
    add_title(slide, "Sans ces garde-fous, l’automatisation ne tient pas")
    guards = [
        ("01", "Qualité des données", "Vérifier que chaque information est valide et à jour."),
        ("02", "Base juridique", "Fixer un fondement RGPD avant tout envoi."),
        ("03", "Droit d’opposition", "Un refus exclut la personne des campagnes suivantes."),
        ("04", "Qualité des messages", "Pas d’e-mail générique. Pas de fait inventé."),
        ("05", "Délivrabilité", "Surveiller rebonds, plaintes et réputation d’envoi."),
        ("06", "Contrôle humain", "Valider les messages et reprendre la main si ça répond."),
    ]
    gap_x = 0.14
    gap_y = 0.12
    width = (12.17 - 2 * gap_x) / 3
    height = 1.48
    for index, (number, title, body) in enumerate(guards):
        col = index % 3
        row = index // 3
        x = 0.58 + col * (width + gap_x)
        y = 1.22 + row * (height + gap_y)
        card(slide, x, y, width, height)
        add_text(slide, x + 0.16, y + 0.12, 0.50, 0.30, number, font=FONT_SEMI, size=13, color=PEACH_DEEP)
        add_text(slide, x + 0.66, y + 0.12, width - 0.84, 0.32, title, font=FONT_SEMI, size=14, color=GREEN, anchor="middle")
        add_text(slide, x + 0.16, y + 0.54, width - 0.32, 0.78, body, size=13, color=INK)
    card(slide, 0.58, 4.42, 12.17, 1.00, fill=SOFT_PEACH)
    add_text(
        slide, 0.78, 4.42, 11.77, 1.00,
        "Une adresse trouvée sur LinkedIn ou dans une base n’autorise pas, à elle seule, une prospection automatisée. Le RGPD et les règles belges des communications électroniques sont à vérifier avant le lancement. Ceci n’est pas un avis juridique.",
        size=13, color=INK, anchor="middle",
    )
    add_takeaway(
        slide,
        "Le bon message, au bon décideur, au bon moment — et une amélioration continue fondée sur les données.",
        y=5.58,
        h=0.78,
    )
    add_text(
        slide, 0.58, 6.48, 10.4, 0.36,
        "Point de vigilance, pas une conclusion juridique.",
        size=10, color=MUTED, anchor="middle",
    )
    add_text(
        slide, 11.05, 6.48, 1.70, 0.36, "13   /   13",
        font=FONT_MED, size=11, color=MUTED, align="right", anchor="middle",
    )
    return slide


def build() -> Presentation:
    prs = Presentation()
    prs.slide_width = Emu(12192000)
    prs.slide_height = Emu(6858000)
    prs.core_properties.title = "Automatisation intelligente de la prospection commerciale – PME Cert"
    prs.core_properties.subject = "Vision stratégique de prospection personnalisée"
    prs.core_properties.category = "Stratégie commerciale"
    prs.core_properties.keywords = "PME Cert, prospection, IA, VCA, ISO"

    slide_cover(prs)
    slide_offer(prs)
    slide_segmentation(prs)
    slide_personas(prs)
    slide_message(prs)
    slide_funnel(prs)
    slide_sequence(prs)
    slide_ai(prs)
    slide_tools(prs)
    slide_analytics(prs)
    slide_learning(prs)
    slide_roadmap(prs)
    slide_guardrails(prs)
    return prs


if __name__ == "__main__":
    presentation = build()
    presentation.save(OUT)
    print(f"Wrote {OUT} · {len(presentation.slides)} slides")
