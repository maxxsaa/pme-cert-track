# PME Cert — pipeline de prise de contact (StarTech)

Dépôt de travail StarTech pour un **MVP d’automatisation** de la prise de contact PME Cert, jusqu’au **premier rendez-vous accepté**.

Équipe : Oscar André, Charles Benoel, Hugo Chausteur, Max Salomon.

## Pour un agent IA

Lire d’abord **`AGENTS.md`**, puis `docs/data-dictionary.md` et `docs/slides-catalog.md`.

## Présentations

| Fichier | Rôle |
| --- | --- |
| **`Slides-Pipeline-latest.pptx`** | Deck technique courant (13 slides) — Excel, PA, GA4, FormSubmit |
| `Slides-Essai-Pipeline.pptx` | Version intermédiaire essai (12 slides) |
| `Slides-Programme.pptx` | Deck programme / cadrage métier (ne pas écraser) |
| `archive/` | Anciennes versions + référence de style |

Détail diapo par diapo : **`docs/slides-catalog.md`**.

## Données

- **Dictionnaire de colonnes** (sans aucune ligne réelle) : `docs/data-dictionary.md`
- **`DATABASE.xlsx` est exclu du dépôt** — base réelle, ne pas committer ni diffuser son contenu
- Fixture fictive locale : `mvp/suivi.xlsx` (`@example.com` uniquement)

## Pipeline d’essai (résumé)

1. Humain pose `statut = pret` dans Excel OneDrive (`suivi.xlsx`, table `Suivi`)
2. Flux Power Automate **Envoyer les lignes prêtes** → Outlook (CTA = hop GA4)
3. Clic → page hop (racine du repo / GitHub Pages) → GA4 + FormSubmit (`PMECERT-CLIC`)
4. Flux **Noter les retours** → `· clic` / `réponse à lire` dans Excel
5. Humain qualifie ; fin au RDV accepté → PME Cert

Détails : `mvp/README.md`.

## Dossiers

| Chemin | Contenu |
| --- | --- |
| `docs/` | Cadrage, dictionnaire, catalogue slides, notes tech |
| `mvp/` | Essai local + doc des flux live |
| `index.html` (+ `confirme.html`, `logo.png`) | Page hop (GA4 + FormSubmit), racine du repo pour GitHub Pages |
| `scripts/` | Générateurs de brouillons PowerPoint |
| `archive/` | Versions antérieures et captures |
| `fonts/` | Police Onest |

## Hors scope de ce dépôt

- Contenu de la base réelle
- ERP Airtable de production (voir `docs/technician_pme_cert.md`)
- Secrets GA4 / OAuth
