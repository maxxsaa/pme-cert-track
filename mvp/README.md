# MVP essai — pipeline PME Cert

## Envoi
- Flux **Envoyer les lignes prêtes** : lignes `statut = pret` → Outlook → Excel.
- CTA du mail : hop GA4 `https://maxxsaa.github.io/pme-cert-track/?id=…&societe=…` puis redirection vers `pme-cert.be/contact/`.

## Retours + clics
- Flux **Noter les retours** : e-mail ULB dont le sujet contient une société du registre.
- Signaux écrits dans `dernier_evenement` : `· reponse`, `· lu`, `· recu`, `· absence`, **`· clic`**.
- Réponse (`RE:`) → `statut = réponse à lire`. Un clic ne change pas le statut.

## Pont clic → Excel (sans HTTP premium)
1. La page hop envoie un e-mail via FormSubmit, sujet `PMECERT-CLIC {id} {societe}`.
2. **Noter les retours** reconnaît `pmecert-clic` et ajoute `· clic` + horodatage.
3. Première fois : ouvrir le mail d’activation FormSubmit reçu sur `certification@pme-cert.be` et confirmer (une fois).

## Tracker
Hop à la racine du dépôt → https://maxxsaa.github.io/pme-cert-track/

## Hors scope essai
DATABASE.xlsx, Airtable (production), HTTP premium Power Automate.
