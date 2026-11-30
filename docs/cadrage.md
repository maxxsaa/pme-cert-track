# Cadrage — validation avec PME Cert

Notes de travail pour les slides. La version validée est `Slides-Programme.pptx`, à la racine. Les notes brutes sont `notes.txt` et `personas.txt`, dans ce dossier.

## Objectif et plafonds

Le seul résultat suivi est l’acceptation d’un premier rendez-vous. Pas de chiffre cible.

- Pas de recherche ni de collecte de nouveaux leads. La base existante est la seule source.
- Rien après l’acceptation du rendez-vous : la rencontre, la vente et le suivi reviennent à PME Cert.
- StarTech prépare et envoie les messages. L’appel est possible seulement après des e-mails sans réponse. Il n’est pas obligatoire. Les pitchs d’appel ne font pas partie de cette validation.
- L’envoi proposé passe par Power Automate et Outlook, branchés sur l’Excel en place. La mesure du clic et du rendez-vous en ligne passe par GA4.

## Personas

Un persona est un problème, pas une taille d’entreprise. Le certificat est un module du message : VCA ou ISO 9001. La fonction et le secteur sont des champs, utilisés seulement s’ils sont connus.

Trois personas fictifs, à faire valider :

1. **Marc D., dirigeant.** On lui demande un certificat pour une offre ou un client. Il sait qu’il doit l’obtenir, pas comment. L’accroche n’affirme pas l’appel d’offres. L’attestation temporaire est une réponse possible de PME Cert, une fois le besoin confirmé. Elle n’est pas annoncée comme un fait sur le prospect, et pas dans le premier message.
2. **Nadia K., responsable qualité.** Déjà certifiée VCA ou ISO 9001 chez un autre organisme. Le message parle de continuité et de souplesse, sans attaquer l’organisme actuel.
3. **Olivier P., dirigeant.** Il ne sait pas que le VCA, ou l’ISO 9001, le concerne. Message court, qui explique sans pousser.

## Ce que la base permet

Champs présents : société, fonction, e-mail, téléphone, LinkedIn.

- Le module VCA ou ISO 9001 n’est rempli que si l’activité de l’entreprise le rend plausible. Sinon le champ reste vide.
- Le problème (Marc, Nadia ou Olivier) n’est pas une étiquette certaine. Le message l’ouvre sans l’affirmer.
- On ne prétend pas connaître un appel d’offres, un certificat en cours, ni l’organisme actuel.

## Mail modulaire

Champs : `{prénom}`, `{société}`, `{certificat}`.

1. Accroche du problème, sans l’affirmer.
2. Une phrase liée au certificat, seulement si le module est rempli.
3. Demande de rendez-vous.

Les exemples du deck sont fictifs. Ils ne décrivent pas de vrais clients.

## Séquence

Premier e-mail, puis une ou plusieurs relances, puis un appel seulement si les e-mails restent sans réponse. La séquence s’arrête si un rendez-vous est accepté, si une réponse doit être traitée, ou si la personne s’oppose. À partir du rendez-vous accepté, PME Cert prend le relais : rencontre, vente et suivi.

## Indicateurs

Réception, lecture, réponse, réponse positive, rendez-vous accepté. La lecture s’interprète avec prudence. Le critère de succès est le rendez-vous accepté.

On devra pouvoir comparer ces indicateurs par persona et par certificat. Aucun volume n’est encore connu.

Le classeur Excel reste la source, modifié sur place. Power Automate lit les lignes à envoyer, expédie le mail via Outlook et réécrit le statut. Le lien de rendez-vous porte le persona, le certificat et l’étape. GA4, sur la page de rendez-vous, classe le clic et l’événement `rendez_vous_accepte`. Il ne mesure ni l’ouverture ni la réponse : celles-ci restent dans Excel.
