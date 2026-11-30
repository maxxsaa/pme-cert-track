# Dictionnaire de données — registre d’essai

Ce document décrit **uniquement la structure** du registre opérationnel utilisé par le pipeline d’essai (`suivi.xlsx` / table Excel **Suivi**).

**Interdit :** reproduire, citer ou committer le contenu de `DATABASE.xlsx` (base réelle). Ce fichier est exclu du dépôt (voir `.gitignore`). Aucune ligne réelle n’est documentée ici.

## Fichiers concernés

| Fichier | Rôle | Dans le dépôt ? |
| --- | --- | --- |
| `DATABASE.xlsx` | Base réelle PME Cert / StarTech | **Non** — jamais |
| OneDrive `suivi.xlsx` (table `Suivi`) | Registre d’essai live (Power Automate) | Non (OneDrive ULB) |
| `mvp/suivi.xlsx` | Fixture locale fictive (`@example.com`) | Oui — données inventées uniquement |

La structure de colonnes de l’essai reprend le même *modèle logique* que la base (identité + hypothèses + pilotage), sans exposer les lignes réelles.

## Colonnes du registre d’essai

| Colonne | Type attendu | Rôle |
| --- | --- | --- |
| `id` | texte | Identifiant stable de la ligne (clé Excel / matching). |
| `societe` | texte | Nom de la société. Sert aussi de filtre sujet pour *Noter les retours*. |
| `prenom` | texte | Prénom du contact (variable mail). |
| `nom` | texte | Nom du contact. |
| `role` | texte | Fonction / rôle. |
| `email` | e-mail | Adresse d’envoi. En essai live : boîte de test ULB uniquement. |
| `linkedin` | URL | Profil LinkedIn si connu. |
| `certificat` | texte | Hypothèse de certificat (ex. VCA, ISO 9001) — **jamais affirmé comme fait** dans le mail 1. |
| `activite` | texte | Activité / secteur (contexte, pas un fait inventé). |
| `persona` | texte | Hypothèse Marc / Nadia / Olivier — **hypothèse**, pas étiquette. |
| `etape` | enum texte | Message à envoyer : `mail1`, `mail2`, `mail3`. |
| `statut` | enum texte | État de la piste (voir ci-dessous). |
| `date_mail_1` | date | Date d’envoi du premier mail (écrite par le flux d’envoi). |
| `date_mail_2` | date | Date d’envoi du mail adapté. Pas de colonne `date_mail_3` dans l’essai actuel. |
| `qualification` | texte | Qualification humaine après lecture (intérêt, RDV, refus, etc.). |
| `dernier_evenement` | texte | Piste d’événements concaténés (`envoi mail1`, `· clic`, `· reponse`, …). |

## Valeurs utiles de `statut`

| Valeur | Signification |
| --- | --- |
| `pret` | Relu, prêt à partir — seule valeur lue par le flux d’envoi. |
| `mail_1_envoye` | Premier message parti. |
| `mail_2_envoye` | Message adapté parti. |
| `mail_3_envoye` | Rappel parti. |
| `réponse à lire` | Retour entrant (`RE:`) — à qualifier par un humain. |
| `rendez-vous accepté` | Fin du pipeline d’essai — remise à PME Cert. |
| `refus` | Arrêt des deux canaux. |

## Signaux dans `dernier_evenement`

Écrits surtout par le flux **Noter les retours** (et l’envoi pour le préfixe `envoi mailX`) :

| Fragment | Origine |
| --- | --- |
| `envoi mail1` / `envoi mail2` / `envoi mail3` | Flux *Envoyer les lignes prêtes* |
| `· clic` + horodatage | Sujet `PMECERT-CLIC` (hop → FormSubmit → boîte) |
| `· reponse` | Sujet `RE:` / `Ré:` |
| `· lu` | Accusé de lecture (`Lu:` / `Read:`) — rare |
| `· recu` | Accusé de remise |
| `· absence` | Réponse automatique / out of office |

## Règles métier (rappel)

- Pas de nouveaux leads dans ce pipeline : on travaille des lignes déjà présentes.
- `certificat` et `persona` sont des **hypothèses** ; le mail 1 n’affirme ni VCA ni ISO.
- Le clic n’altère pas `statut` ; seule une réponse `RE:` passe en `réponse à lire`.
- Production PME Cert : viser **Airtable** (ERP), pas un second Excel parallèle — voir `docs/technician_pme_cert.md`.
