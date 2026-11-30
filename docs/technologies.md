# Technologies envisagées

Rien n’est installé. Ce document choisit une pile possible, compatible avec le processus et avec le plafond de 100 euros pour les modèles de langage. Le registre reste le classeur déjà confié par PME Cert.

## Le registre : Excel, dans Microsoft 365

La prospection reste dans Microsoft, comme convenu. Le classeur est lu et mis à jour sur place. Les colonnes ajoutées portent la piste, l’étape, le statut et les dates. Elles ne remplacent pas les champs d’origine.

C’est la source unique. L’envoi, la réponse qualifiée et le rendez-vous pris par téléphone y sont écrits. Un rendez-vous pris en ligne y est écrit aussi, pour que la ligne s’arrête même si personne ne rouvre l’outil de mesure.

## L’envoi : Power Automate et Outlook

Un flux Power Automate lit les lignes au statut « prêt à partir », envoie depuis une boîte Outlook de PME Cert, puis réécrit la date et le statut.

Le lien de chaque message est construit dans le flux à partir de la ligne :

`persona`, `certificat` (ou `vide`), `etape` (`mail1`, `mail2`, `mail3`).

La place de l’envoi dans le flux est celle-ci : le flux n’expédie que ce statut. La relecture humaine le pose pour le premier message. Elle peut le poser en lot.

Microsoft Graph, appelé par un petit programme, fait le même travail et rend le journal des envois plus simple. On ne le retient que si Power Automate bloque sur la boîte ou sur les droits du classeur. La proposition montrée à PME Cert reste Power Automate.

## La mesure : GA4 sur la page de rendez-vous

Une balise GA4 sur la page où le lien arrive. La confirmation du créneau envoie un événement `rendez_vous_accepte`. Les trois repères du lien servent à comparer les visites par persona, par certificat et par étape.

GA4 voit le clic et le rendez-vous pris sur cette page. Il ne voit pas l’ouverture du mail, ni la réponse, ni l’appel. L’ouverture n’est recopiée dans Excel que si Outlook la signale. Sinon ce signal reste vide. La réponse et le rendez-vous par téléphone sont saisis dans le statut.

Les indicateurs lus ensemble : réception, lecture, clic, réponse, réponse positive, rendez-vous accepté. Le rendez-vous accepté est le seul critère de succès.

## Le modèle de langage : un petit modèle, plafond à 100 euros

Un accès API, un modèle petit et peu cher, suffit pour la piste par société et pour les brouillons du mail 2 et des réponses. Le programme qui appelle l’API :

- envoie seulement les champs utiles de la ligne, pas la base ;
- refuse une sortie qui affirme un fait absent de ces champs ;
- écrit le brouillon dans le classeur, sans l’envoyer ;
- additionne le coût et s’arrête à 100 euros.

Le choix précis du fournisseur peut attendre le premier essai sur quelques lignes. Le plafond, le journal et le petit modèle sont les contraintes. Ils comptent plus que la marque.

## LinkedIn : aucun outil d’envoi

Pas d’API utilisable pour une séquence depuis un compte personnel, et pas d’outil qui clique à la place de quelqu’un. Le texte préparé vit dans Excel. L’envoi est manuel.

## Écarté

- Collecter de nouveaux contacts.
- Faire rechercher au modèle des informations hors de la ligne.
- Envoyer le mail 1 sans relecture du lot.
- Automatiser les actions sur LinkedIn.
- Mesurer l’ouverture dans GA4 : ce n’est pas un outil de boîte mail.
