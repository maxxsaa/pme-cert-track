# Catalogue des présentations

Ce fichier dit **quel fichier ouvrir**, ce que chaque version contient, et l’ordre historique. Destiné aux humains et aux agents IA.

## Quelle version utiliser ?

| Priorité | Fichier | Usage |
| --- | --- | --- |
| **Courante (essai technique)** | `Slides-Pipeline-latest.pptx` | Deck à jour du MVP live : Excel, Power Automate, hop GA4, FormSubmit, parcours client. **13 slides.** |
| Intermédiaire essai | `Slides-Essai-Pipeline.pptx` | Première version « essai pipeline » (12 slides). Avant parcours fléché et avant formulation GA4/FormSubmit finalisée. |
| Cadre métier / réunion | `Slides-Programme.pptx` | Deck programme validé (personas, parcours, KPI). **Ne pas écraser.** 11 slides. |
| Archive stratégique | `archive/PME-Cert-prospection.pptx` | Deck stratégique généré (`scripts/build_deck.py`). |
| Archive ancienne | `archive/PME-Cert-slides.pptx` | Copie ancienne du premier deck stratégique — **ne pas modifier.** |
| Référence style | `archive/Exemple-style.pptx` | Exemple de mise en page (autre projet) — pas du contenu PME Cert. |

Les générateurs Python (`scripts/build_*.py`) écrivent surtout dans `archive/` ou régénèrent un brouillon. **Ne pas régénérer par-dessus `Slides-Pipeline-latest.pptx` ni `Slides-Programme.pptx` sans demande explicite.**

---

## A. `Slides-Pipeline-latest.pptx` (courante — 13 slides)

Chapitres nav : Essai · Registre · Messages · Flux · Suite.

| # | Titre | Contenu |
| --- | --- | --- |
| 01 | Pipeline de prise de contact — Première Version | Intro StarTech / PME Cert, équipe, essai fictif uniquement. |
| 02 | Ce que cet MVP couvre | Périmètre : base structurelle, envoi contrôlé (`pret`), retours (réponse + clic), hors essai (vente, Airtable). Arrêt au 1er RDV accepté. |
| 03 | Architecture de l’essai | Excel = registre unique. Flux *Envoyer* + *Noter*. Hop GA4 + FormSubmit pour ramener le clic dans Excel (MVP sans licence PA premium). |
| 04 | Parcours d’un contact | Scénario L01 (Camille) en 8 étapes avec flèches. **Orange = humain**, **vert = auto**. Pret → envoi → clic → hop → · clic Excel → réponse → marquage → qualification. |
| 05 | Le rôle de chaque colonne | Identité / hypothèses / pilotage + liste des statuts utiles. |
| 06 | Remplissage du tableau, pas à pas | Cycle de vie : avant envoi → après envoi → après réponse (avec · clic possible). |
| 07 | Les trois messages | Mail 1 général, mail 2 adapté (certificat en hypothèse), mail 3 rappel. |
| 08 | Exemple · mail 1 | Contenu type + CTA via hop. |
| 09 | Exemple · mail 2 | Variables `{prenom}`, `{societe}`, `{certificat}`, `{etape}` ; interdits (inventer AO, certificat en cours, autre organisme). |
| 10 | Flux d’envoi sur Power Automate | Manuel → filtre `pret` → compose mail → patch Excel. |
| 11 | Flux des retours | Déclencheur Outlook ; signaux dont `PMECERT-CLIC` → `· clic` ; `RE:` → `réponse à lire`. |
| 12 | Test vs production | Prouvé en test vs à brancher (boîte PME Cert, Airtable, relance, RDV web). |
| 13 | Suite proposée | Ton, Airtable, compte d’envoi, délai de relance. |

---

## B. `Slides-Essai-Pipeline.pptx` (intermédiaire — 12 slides)

Même famille que *latest*, **sans** la diapo « Parcours d’un contact », et formulations plus anciennes sur le clic (souvent : bouton direct contact / clic pas encore dans Excel).

| # | Titre |
| --- | --- |
| 01 | Essai du pipeline de prise de contact |
| 02 | Ce que l’essai couvre |
| 03 | Architecture de l’essai |
| 04 | Le registre : ce que chaque colonne fait |
| 05 | Remplissage du tableau, pas à pas |
| 06 | Les trois messages |
| 07 | Exemple · mail 1 |
| 08 | Exemple · mail 2 |
| 09 | Flux d’envoi |
| 10 | Flux des retours (accent sur la réponse ; Lu = exception) |
| 11 | Test vs production |
| 12 | Suite proposée |

Générateur associé : `scripts/build_essai.py` (ne pas écraser *latest* avec).

---

## C. `Slides-Programme.pptx` (cadre métier — 11 slides)

Deck de cadrage (réunion), pas le détail technique Power Automate.

| # | Thème |
| --- | --- |
| 01 | Titre — prise de contact jusqu’au 1er RDV |
| 02 | Cadre de la réunion / cible RDV |
| 03 | Persona = problème à résoudre |
| 04 | Trois problèmes / profils (Marc, Nadia, Olivier) |
| 05 | On remplit ce que la base contient ; hors base ≠ fait |
| 06 | Aperçu message fictif (variables) |
| 07 | Arrêt au rendez-vous accepté |
| 08 | On automatise le brouillon, pas la décision |
| 09 | KPI — critère = RDV accepté |
| 10 | Analytics : Excel + envoi + GA4 |
| 11 | Ce que retenir |

---

## D. Archives stratégiques (`archive/PME-Cert-*.pptx`)

13 slides chacune (prospection / ancienne copie) : besoin client, personas, funnel, séquence VCA, IA + humain, briques système, KPI, apprentissage, pilote, garde-fous. Générateur : `scripts/build_deck.py` → `archive/PME-Cert-prospection.pptx`.

`archive/Exemple-style.pptx` : **référence visuelle uniquement**, autre marque.

---

## Chronologie utile pour un agent

1. Cadre métier → `Slides-Programme.pptx` + `docs/processus.md`, `docs/personas.txt`.
2. Premier essai technique documenté → `Slides-Essai-Pipeline.pptx`.
3. MVP live (GA4 hop + FormSubmit + parcours) → **`Slides-Pipeline-latest.pptx`**.
4. Structure colonnes sans données réelles → `docs/data-dictionary.md`.
5. Ne jamais committer ni citer le contenu de `DATABASE.xlsx`.
