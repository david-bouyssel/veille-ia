# Utiliser la veille IA au quotidien

Ce guide explique comment ajouter un lien, le décrire et noter ce que vous avez testé :

1. [depuis le navigateur d'un PC](#1-depuis-le-navigateur-dun-pc) ;
2. [depuis un smartphone, avec l'application Raindrop](#2-depuis-un-smartphone-avec-lapplication-raindrop) ;
3. [depuis un smartphone, avec le navigateur seul](#3-depuis-un-smartphone-avec-le-navigateur-seul).

La mise en place initiale (compte, jeton, secret GitHub) est dans le [README](../README.md#ajouter-des-liens-avec-raindrop).

---

## Comment ça se synchronise

```
PC (extension ou app.raindrop.io) ─┐
Smartphone (appli Raindrop)       ─┼─► Raindrop.io ──(toutes les heures)──► site public
Smartphone (navigateur)           ─┘   synchro immédiate                    david-bouyssel.github.io/veille-ia
                                       entre vos appareils
```

- **Entre vos appareils**, la synchro est **immédiate** : un lien enregistré sur le téléphone apparaît aussitôt dans Raindrop sur le PC, et inversement. Vous n'avez rien à faire.
- **Sur le site public**, il apparaît **en moins d'une heure**.
  - Pour l'avoir tout de suite, depuis un PC : dépôt GitHub → onglet **Actions** → **Publier** → **Run workflow**.
  - Sur le téléphone, vous n'avez pas besoin de GitHub : il suffit d'attendre.
- Seule la collection **Veille IA** est publiée (par son numéro, `77985601`, réglé dans `config.json`). Vos autres collections Raindrop restent privées.
- **Entretien automatique** : le workflow « Garder actif » empêche GitHub de suspendre la mise à jour horaire quand le dépôt reste longtemps sans changement. Vous n'avez rien à faire : voir [Entretien automatique](#entretien-automatique-garder-actif).

> ⚠️ **Tout ce qui est dans « Veille IA » est public, notes et essais compris.** Rien de confidentiel (informations internes à l'employeur, URL d'intranet…). Pour garder un lien pour vous, ajoutez le tag `privé`.

---

## Le mémo de saisie (le même partout)

| Je veux… | Je fais… |
|---|---|
| ranger le lien | Je choisis la **collection** : **Veille IA** ou l'une de ses sous-collections (Copilot, How to prompt…) |
| le décrire | J'écris la **1re ligne de la note**. Si je n'écris rien, la description de la page est reprise |
| indiquer où j'en suis | J'ajoute un **tag** : `à-tester`, `en-cours`, `testé`, `adopté` ou `abandonné`. Sans tag, le lien est « à tester » |
| noter un essai | J'ajoute une ligne à la note : `essai 08/12 · outil · 4/5 · résultat` |
| garder une citation | Je fais un **surlignage** (highlight) dans Raindrop |
| ne pas publier le lien | J'ajoute le tag `privé` |

**Exemple de note :**

```
Atelier pas à pas, très complet pour démarrer avec Copilot
essai 02/12 · VS Code (PC perso) · 5/5 · parfait, 2h
essai 05/12 · PC pro · 3/5 · bloqué par le proxy à l'étape 4
```

Chaque champ d'un essai est facultatif. `essai 05/12 · rien compris` suffit. Les séparateurs possibles sont `·` et `|`. La date s'écrit `05/12`, `05/12/2026` ou `2026-12-05`.

**Le cycle de vie d'un lien :**

1. Je le trouve et je l'enregistre avec une description d'une ligne. Il est `à-tester`.
2. Je commence à le tester : je passe le tag à `en-cours`.
3. J'ajoute une ligne `essai …` à chaque essai.
4. Je conclus : `testé`, `adopté` ou `abandonné`. Si un lien a plusieurs tags de statut, c'est le plus avancé qui compte. Pensez quand même à retirer l'ancien.

---

## 1. Depuis le navigateur d'un PC

### Installer (une fois par PC)

Installez l'extension **Raindrop.io** pour votre navigateur depuis https://raindrop.io/download : Chrome, Edge, Firefox, Brave, Opera et Safari sont pris en charge. Connectez-vous ensuite avec votre compte. Épinglez l'icône 💧 dans la barre d'outils pour l'avoir sous la main.

> **PC pro :** si l'installation d'extensions est bloquée, ou si la charte informatique l'interdit, sautez cette étape et utilisez **https://app.raindrop.io** dans un onglet (voir plus bas). Aucun jeton ni accès GitHub n'est nécessaire sur ce PC.

### Ajouter le lien de la page ouverte

1. Cliquez sur l'icône 💧, ou faites un clic droit sur la page → **Raindrop.io → Enregistrer**. Un raccourci clavier se règle dans les paramètres de l'extension.
2. Dans la fenêtre qui s'ouvre :
   - **Collection** : **Veille IA** ou une sous-collection ;
   - **Note** : la description sur la 1re ligne ;
   - **Tags** : par exemple `à-tester`.
3. C'est enregistré automatiquement. Il n'y a pas de bouton à valider ; fermez simplement la fenêtre.

Pour enregistrer un **lien sans l'ouvrir**, faites un clic droit sur le lien → **Raindrop.io → Enregistrer le lien**.

### Sans extension : app.raindrop.io

1. Copiez l'adresse de la page (Ctrl+L, puis Ctrl+C).
2. Ouvrez https://app.raindrop.io, puis la collection **Veille IA** ou une sous-collection.
3. Cliquez sur **+** (Ajouter) → collez l'adresse → **Enregistrer**.
4. Ouvrez le lien créé pour remplir **Note** et **Tags**.

Astuce : gardez app.raindrop.io dans un onglet épinglé.

### Noter un essai ou changer le statut

1. Retrouvez le lien : dans l'extension, cliquez sur 💧 depuis la page déjà enregistrée et la fiche s'ouvre. Sinon, cherchez-le sur app.raindrop.io (barre de recherche en haut).
2. Ajoutez une ligne `essai …` à la **Note**, puis changez le **tag** de statut.

---

## 2. Depuis un smartphone, avec l'application Raindrop

### Installer (une fois)

Installez **Raindrop.io** depuis le Play Store (Android) ou l'App Store (iPhone), puis connectez-vous avec votre compte.

### Ajouter un lien depuis n'importe quelle appli

Cela marche depuis Chrome, YouTube, LinkedIn, X, un mail, Slack, etc.

1. Appuyez sur **Partager** dans l'appli où se trouve le lien.
2. Choisissez **Raindrop.io**. La 1re fois, il faut parfois appuyer sur **Plus** pour le trouver. Épinglez-le ensuite pour qu'il apparaisse en premier.
3. Dans la petite fenêtre Raindrop :
   - **Collection** : **Veille IA** ou une sous-collection ;
   - **Note** : la description, en 1re ligne ;
   - **Tags** : `à-tester`.
4. Validez.

Pour aller vite, il suffit de choisir la collection. Vous ajouterez la description plus tard depuis le PC, et le lien sera de toute façon « à tester ».

### Noter un essai ou changer le statut

1. Ouvrez l'appli Raindrop → **Veille IA**, ou utilisez la recherche 🔍.
2. Faites un appui long sur le lien (ou ⋯) → **Modifier**.
3. Ajoutez une ligne `essai …` à la **Note** et changez le **tag** de statut.

---

## 3. Depuis un smartphone, avec le navigateur seul

C'est le cas où vous ne voulez pas, ou ne pouvez pas, installer l'appli Raindrop.

### Préparer (une fois) : un raccourci sur l'écran d'accueil

1. Ouvrez **https://app.raindrop.io** dans Chrome (Android) ou Safari (iPhone), puis connectez-vous.
2. Créez le raccourci :
   - Chrome : menu **⋮** → **Ajouter à l'écran d'accueil** (ou **Installer l'application**) ;
   - Safari : bouton **Partager** → **Sur l'écran d'accueil**.

Vous avez maintenant une icône Raindrop qui s'ouvre comme une appli.

### Ajouter un lien

1. Sur la page à garder, copiez son adresse :
   - Chrome : touchez la barre d'adresse → icône **Copier** ;
   - ou **Partager** → **Copier le lien**.
2. Ouvrez Raindrop depuis l'écran d'accueil → collection **Veille IA** ou une sous-collection.
3. Touchez **+** → collez l'adresse → **Enregistrer**.
4. Touchez le lien créé pour remplir **Note** (la description) et **Tags**.

### Noter un essai ou changer le statut

Même chose que sur PC : ouvrez app.raindrop.io, trouvez le lien (recherche 🔍), puis modifiez la **Note** (ligne `essai …`) et le **tag**.

> Sans l'appli, Raindrop n'apparaît pas dans le menu **Partager**. C'est pourquoi on passe par « copier l'adresse puis coller ». Si vous enregistrez souvent depuis le téléphone, l'appli (cas 2) est nettement plus rapide.

---

## Et les favoris du navigateur ?

Le site ne lit **que Raindrop** : les favoris de votre navigateur ne sont pas synchronisés avec lui. Floccus était utilisé auparavant et a été abandonné ; l'ancien fichier `bookmarks.xbel` est gardé dans le dépôt pour l'historique.

- **Pour publier un lien**, il faut l'enregistrer dans Raindrop (collection Veille IA). Un simple favori du navigateur ne suffit pas.
- **Pour avoir les liens de la veille dans les favoris du navigateur**, téléchargez **tout télécharger (.html)** sur le site, puis importez le fichier. C'est une copie ponctuelle : réimportez-la de temps en temps.

## Consulter et partager

- **Le site** : https://david-bouyssel.github.io/veille-ia/. Il marche sur PC et sur téléphone, sans compte.
- **Les filtres** : les boutons de statut en haut de la liste. L'adresse change, on peut donc la partager :
  - liens à tester : https://david-bouyssel.github.io/veille-ia/#statut=a-tester
  - liens adoptés : https://david-bouyssel.github.io/veille-ia/#statut=adopte
- **Les favoris** : cochez des liens ou des dossiers, puis **Télécharger la sélection** pour obtenir un fichier à importer dans n'importe quel navigateur.
- **Pour vous** : l'appli ou app.raindrop.io montrent tout, liens privés compris.

---

## Entretien automatique (Garder actif)

**Pourquoi.** GitHub suspend les tâches planifiées d'un dépôt public **après 60 jours sans commit**. Comme vos liens arrivent par Raindrop, le dépôt lui-même ne change presque jamais. Sans entretien, la mise à jour horaire du site s'arrêterait au bout de deux mois, sans prévenir.

**Ce que fait « Garder actif ».**
- Chaque **lundi**, il regarde la date du dernier commit du dépôt.
- S'il date de **30 jours ou plus**, il écrit la date du jour dans `.github/activite.txt` et commite ce fichier au nom de `github-actions[bot]`, avec le message « *Maintien de l'activité du dépôt (évite la suspension des tâches planifiées)* ».
- Sinon, il ne fait rien.

Il y a donc au plus un commit par mois environ, et seulement quand le dépôt est inactif. Il ne touche **qu'à ce fichier**, et c'est le **seul** workflow autorisé à écrire dans le dépôt : « Publier » ne fait que lire.

**Le vérifier (depuis un PC).** Dépôt GitHub → onglet **Actions** → **Garder actif** : les runs du lundi doivent être verts. Le message « rien à faire » est normal tant que le dépôt a bougé dans le mois.

**Le lancer à la main.** **Actions** → **Garder actif** → **Run workflow**. Cochez **forcer** pour commiter même si le dernier commit est récent, par exemple après avoir réactivé les workflows.

Vous n'avez **rien à faire au quotidien**, ni sur le téléphone ni sur le PC.

---

## En cas de problème

| Symptôme | Cause probable et solution |
|---|---|
| Le lien n'est pas sur le site après une heure | Il n'est pas dans **Veille IA** (vérifiez la collection), il porte le tag `privé`, ou la publication a échoué : onglet **Actions** du dépôt, run « Publier » en rouge |
| Run « Publier » en rouge, message « Jeton Raindrop refusé » | Le jeton a été supprimé ou changé : créez-en un nouveau (README, section « 3. Le jeton Raindrop ») et mettez à jour le secret `RAINDROP_TOKEN` |
| Run en rouge, message « Collection Raindrop introuvable » | La collection n° `77985601` a été supprimée : indiquez le numéro de la nouvelle dans `config.json` (`raindrop.collection`). C'est le nombre à la fin de l'adresse `app.raindrop.io/my/…` |
| L'essai n'apparaît pas | La ligne doit **commencer** par `essai`, et ne pas être la 1re ligne de la note : la 1re ligne est la description |
| Le statut ne change pas | Vérifiez l'orthographe du tag (`testé`, `adopté`…). Accents, majuscules et `#` sont ignorés. Si plusieurs tags de statut sont posés, le plus avancé l'emporte |
| Un lien supprimé reste sur le site | Il est encore dans une autre sous-collection de Veille IA, ou la mise à jour horaire n'est pas encore passée : attendez, ou lancez « Publier » à la main |
| Un lien apparaît en double | Normalement impossible : les liens de même adresse sont fusionnés, `www`, `/` final et `#ancre` ignorés. Si ça arrive, les deux adresses diffèrent vraiment (paramètres `?…`) : gardez-en une seule dans Raindrop |
| Plus de mise à jour automatique depuis longtemps | Un workflow a été suspendu. Onglet **Actions** : si « Publier » ou « Garder actif » affiche un bandeau de désactivation, ouvrez-le puis **Enable workflow**, pour les deux. Lancez ensuite « Garder actif » avec **forcer** coché, puis « Publier » |
| Des commits « Maintien de l'activité du dépôt » apparaissent dans l'historique | C'est normal : c'est [Garder actif](#entretien-automatique-garder-actif), au plus une fois par mois quand le dépôt est inactif |
| Run « Garder actif » en rouge | Ouvrez le run pour lire le message. Cause la plus probable : une règle de protection de la branche `main` (Settings → Branches ou Rules) empêche `github-actions[bot]` de pousser. Autorisez-le, ou retirez la règle |
