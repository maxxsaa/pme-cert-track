# Guide pour un agent IA — projet PME Cert (StarTech)

## Mission du dépôt

Pipeline d’essai de **prise de contact** jusqu’au **premier rendez-vous accepté**. Stack d’essai : Excel OneDrive + Power Automate + Outlook + page hop (GA4 + FormSubmit). Pas de nouveaux leads ; pas d’envoi depuis `DATABASE.xlsx`.

## Interdits absolus

- Lire, citer, résumer ligne par ligne, ou committer **`DATABASE.xlsx`** (base réelle). Structure seule : `docs/data-dictionary.md`.
- Contacter des clients réels depuis ce dépôt.
- Utiliser le connecteur HTTP premium Power Automate comme solution (licence gratuite).
- Écraser `Slides-Programme.pptx` ou `Slides-Pipeline-latest.pptx` par une régénération aveugle.

## Fichiers à lire en premier

1. `README.md` — carte du dépôt  
2. `docs/data-dictionary.md` — colonnes du registre  
3. `docs/slides-catalog.md` — quelle présentation ouvrir  
4. `mvp/README.md` — flux live (envoi, retours, clic)  
5. `docs/processus.md` / `docs/automatisation.md` / `docs/technologies.md` — cadrage  
6. `docs/technician_pme_cert.md` — ERP production = Airtable  

## Architecture runtime (essai)

```
Excel suivi.xlsx (statut=pret)
  → flux « Envoyer les lignes prêtes » → Outlook
  → CTA = hop https://maxxsaa.github.io/pme-cert-track/?id=…&societe=…
  → GA4 (événement clic) + FormSubmit (mail PMECERT-CLIC)
  → flux « Noter les retours » → Excel (· clic / réponse à lire)
  → humain qualifie
```

Flux PA utiles : **Envoyer les lignes prêtes**, **Noter les retours**.  
Orphelin à ignorer/supprimer : **Button -> HTTP** (test premium).

Source hop : fichiers à la **racine** (`index.html`, `confirme.html`, `logo.png`, `gas-clic.gs`) — GitHub Pages sur le repo unique `maxxsaa/pme-cert-track` (`https://maxxsaa.github.io/pme-cert-track/`).

## Présentations

Voir `docs/slides-catalog.md`. Deck technique courant : **`Slides-Pipeline-latest.pptx`**.

## MVP local

```bash
.venv/bin/python mvp/pipeline.py demo
```

Adresses `@example.com` seulement. `mvp/suivi.xlsx` = fixture fictive.

## Secrets

Jamais dans le dépôt : tokens GA4 Measurement Protocol, OAuth gcloud, mots de passe. Config locale hors repo (`~/.config/gcloud-pme-cert` côté machine de travail).
