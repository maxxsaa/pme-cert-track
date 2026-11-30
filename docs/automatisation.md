# Ce qui s’automatise

Le brouillon et le registre peuvent avancer seuls. L’envoi du premier message d’une ligne, la lecture d’une réponse, l’appel et le rendez-vous restent une décision humaine. Le détail du processus est dans `processus.md`.

## Par étape

| Étape | Seul | Avec relecture | Humain |
| --- | --- | --- | --- |
| Hypothèse de persona et de certificat, à partir de la société et de la fonction | Préparer une piste et un degré de confiance | Corriger la piste avant le mail 2 | |
| Mail 1, texte général | Remplir le prénom et la société, poser le lien | Relire le lot avant l’envoi | Décider d’envoyer |
| Silence, délai écoulé | Proposer le passage au message suivant | | Laisser partir, ou retenir la ligne |
| Mail 2 | Rédiger la première partie à partir de la personne, de la société, de la fonction et de la piste | Relire chaque brouillon | Envoyer |
| Mail 3 | Reprendre un rappel court par persona, avec les mêmes champs | Relire | Envoyer |
| Réponse reçue | Déposer un brouillon de réponse | Réécrire et envoyer | Qualifier : intérêt, refus, rendez-vous |
| Clic sur le lien | Le noter sur la ligne | | Décider de ne pas enchaîner trop vite |
| Rendez-vous en ligne | Le noter, arrêter la séquence | | Transmettre la ligne à PME Cert |
| Appel | Rappeler que la ligne y est arrivée | | Passer l’appel, ou ne pas le passer |
| LinkedIn | Préparer la note et la file d’attente | | Ouvrir le profil et envoyer |

La suite commerciale après le rendez-vous n’est pas dans ce tableau. Elle est chez PME Cert.

## Comment le registre et l’envoi se parlent

La base reste le classeur. On y ajoute des colonnes de travail : persona supposé, certificat supposé, étape, statut, dates, qualification de la réponse.

Un flux ne lit que les lignes dont le statut autorise l’envoi. Il compose le message, l’expédie, puis écrit la date et le nouveau statut. Le lien de rendez-vous emporte le persona, le certificat et l’étape, pour que la mesure retrouve la ligne.

Le premier envoi d’une ligne attend un statut posé par une personne, du type « relu, prêt à partir ». Les relances peuvent partir ensuite seules tant que la ligne reste silencieuse, dans le délai fixé, et tant que personne n’a répondu ni cliqué le jour même.

## Les appels au modèle de langage

Le budget est de 100 euros. Il sert à personnaliser, pas à chercher des leads.

Trois usages, dans cet ordre :

1. **Une piste par société.** Société et fonction entrent. Sortent un persona supposé, un certificat ou le vide, et une confiance. Le résultat est gardé : deux personnes de la même société ne coûtent pas deux appels.
2. **Le mail 2, et la réponse à un vrai message.** Le modèle rédige à partir des champs de la ligne et de la piste. Il ne reçoit pas le droit d’inventer un appel d’offres, un certificat en cours, ni un organisme.
3. **Le mail 1 et le mail 3 restent des textes fixes.** Le mail 3 a une variante par persona, écrite à l’avance. Aucun appel pour eux.

Garde-fous : un petit modèle, un journal de chaque appel avec son coût, un arrêt net à 100 euros. À cette taille de texte, le budget couvre largement la base actuelle. Il ne couvre pas une recherche sur le web pour chaque ligne, ni un grand modèle relancé plusieurs fois sur le même contact.

## LinkedIn

L’envoi LinkedIn ne s’automatise pas.

Le réseau n’offre pas d’accès pour enchaîner, depuis un compte personnel, invitations et messages vers les profils d’une base. Les outils qui le font passent par le navigateur, contre les règles du service, et peuvent faire restreindre le compte utilisé. On ne les branche pas.

Ce qui s’automatise : la note, rangée sur la ligne à côté de l’URL, et une liste des profils à traiter aujourd’hui. Une personne ouvre LinkedIn, colle, envoie. Le statut revient dans le classeur.

## Ce qui ne part jamais seul

- Le premier envoi d’une ligne, avant relecture du lot.
- Une réponse à un message reçu.
- L’appel.
- La tenue du rendez-vous.
- Un message après un refus.
- Une affirmation qui n’est pas dans la base.
