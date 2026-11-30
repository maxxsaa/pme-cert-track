# Processus de prise de contact

Décision de travail, avant toute mise en œuvre. La base existante est la seule source. On ne l’ouvre pas dans ce document, et on n’y ajoute personne.

Le résultat suivi est un premier rendez-vous accepté. À partir de là, PME Cert tient la rencontre, la vente et le suivi. Un refus ou une opposition arrête tout, sur les deux canaux.

## Ce qu’une ligne permet de dire

Chaque envoi s’appuie sur la personne, sa société, sa fonction, et le persona qu’on suppose. Le persona est une hypothèse, pas une étiquette.

| On peut s’en servir | On peut le supposer | On ne l’affirme pas |
| --- | --- | --- |
| Société | VCA, si l’activité le suggère | Un appel d’offres en cours |
| Fonction | ISO 9001, si la qualité le suggère | Un certificat déjà en cours |
| E-mail | Le problème : Marc, Nadia ou Olivier | Le nom d’un autre organisme |
| Téléphone | | |
| Profil LinkedIn | | |

Si l’activité ne suggère ni VCA ni ISO 9001, le certificat reste vide. Le premier message n’utilise pas ce champ.

Les trois problèmes, pour les messages 2 et 3 :

- **Marc.** On lui demande un certificat, il ne sait pas comment l’obtenir. L’attestation temporaire n’est proposée qu’une fois le besoin confirmé, jamais dans le premier message.
- **Nadia.** Le certificat existe déjà ailleurs. Le message parle de continuité et de souplesse, sans citer l’organisme actuel.
- **Olivier.** Il ne sait pas que le sujet le concerne. Le message explique, sans pousser.

## L’arbre

Le canal principal est l’e-mail. Trois messages, puis un appel possible. On n’avance que s’il n’y a ni réponse, ni rendez-vous, ni refus.

```mermaid
flowchart TD
  ligne[Ligne de la base] --> m1[Mail 1 : général]
  m1 --> attente{Dans le délai}
  attente -->|Rendez-vous pris| relais[PME Cert prend le relais]
  attente -->|Réponse| lecture[Une personne lit et qualifie]
  attente -->|Refus| stop[Arrêt des deux canaux]
  attente -->|Silence| m2[Mail 2 : adapté]
  lecture -->|Rendez-vous| relais
  lecture -->|Intérêt, sans date| lien[Renvoyer le lien, puis attendre]
  lecture -->|Refus| stop
  lien --> attente
  m2 --> attente2{Dans le délai}
  attente2 -->|Rendez-vous pris| relais
  attente2 -->|Réponse| lecture
  attente2 -->|Refus| stop
  attente2 -->|Silence| m3[Mail 3 : rappel adapté]
  m3 --> attente3{Dans le délai}
  attente3 -->|Rendez-vous pris| relais
  attente3 -->|Réponse| lecture
  attente3 -->|Refus| stop
  attente3 -->|Silence| appel[Appel possible, pas obligatoire]
  appel -->|Rendez-vous| relais
  appel -->|Refus ou sans suite| stop
```

Un clic sur le lien, sans réponse, ne fait pas avancer l’arbre. On laisse la personne lire, et quelqu’un regarde le clic avant le message suivant.

Délai proposé entre deux étapes, à confirmer avec PME Cert : quatre jours ouvrés sans réponse. Une absence du bureau repousse le délai, elle ne compte pas comme un silence.

## Mail 1, le même pour tout le monde

Le fond est général. Il ne choisit pas un persona et ne cite ni VCA ni ISO 9001. Le prénom et la société personnalisent l’adresse quand ils sont dans la ligne.

Trois parties, courtes :

1. Une information : une certification aide l’entreprise à être crue par ses propres clients.
2. PME Cert, en quelques lignes : accompagnement, réactivité, rendez-vous pour voir si le sujet la concerne.
3. L’appel à l’action : un administrateur de PME Cert prend trente minutes, avec des questions. Le premier rendez-vous est offert. Le lien sert à le prendre.

## Mail 2, adapté

Même squelette. Seule la première partie change. Elle part de la fonction, de la société, et du problème supposé. Le certificat n’apparaît que si l’hypothèse est plausible, et la phrase reste une ouverture, pas un constat.

## Mail 3, rappel adapté

Plus court, autre angle, même demande de rendez-vous. Il rappelle le lien. Il ne répète pas le mail 2 et n’ajoute aucun fait nouveau sur la personne.

## L’appel

Dernier recours, après les trois messages sans réponse. Une personne de l’équipe passe l’appel. Le texte de l’appel n’est pas écrit ici. S’il décroche un rendez-vous, la ligne part chez PME Cert. S’il n’y a pas de suite, la ligne s’arrête.

## LinkedIn, second canal

Le profil est un champ de la base, pas une étape de l’arbre e-mail. On prépare une note courte, du même ton que le message en cours, et une personne l’envoie à la main.

LinkedIn ne remplace pas un mail, et ne continue pas après un refus, un rendez-vous, ou l’arrêt de la séquence. Il est utile quand l’adresse manque ou revient en erreur, ou quand les mails restent sans réponse et que le profil est présent.

## Ce qui arrête la ligne

- Rendez-vous accepté : transmission à PME Cert.
- Réponse à lire : un humain qualifie avant toute suite automatique.
- Refus ou opposition : plus aucun message, plus aucune note LinkedIn.
- Fin de l’appel sans suite.

## Ce qu’on note à chaque étape

Pour chaque ligne : l’étape atteinte, les dates d’envoi, le persona supposé, le certificat supposé ou vide, et le statut. Les statuts utiles sont : à contacter, mail envoyé, réponse à lire, réponse positive, rendez-vous accepté, refus, appel possible, arrêté.

La lecture et le clic sont des signaux. Le succès reste le rendez-vous accepté. Aucun quota n’est fixé avant les premiers envois.
