# Utiliser la veille IA au quotidien

Ce guide explique comment ajouter un lien, le décrire et noter ce que vous avez testé :

1. [depuis le navigateur d'un PC](#1-depuis-le-navigateur-dun-pc) ;
2. [depuis un smartphone, avec l'application Raindrop](#2-depuis-un-smartphone-avec-lapplication-raindrop) ;
3. [depuis un smartphone, avec le navigateur seul](#3-depuis-un-smartphone-avec-le-navigateur-seul).

Il explique aussi [comment Raindrop et Floccus cohabitent](#raindrop-et-floccus).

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

## Raindrop et Floccus

Le site peut recevoir des liens de **deux sources**, qui ne se parlent pas entre elles :

```
Firefox (dossier IA) ⇄ Floccus ⇄ bookmarks.xbel (dans le dépôt) ─┐
                                                                 ├─► build.py ─► site
Raindrop (collection Veille IA) ──── API, toutes les heures ─────┘
```

### Ce que fait chacun

| | Floccus | Raindrop |
|---|---|---|
| Où on saisit | Les favoris de Firefox (dossier `IA`) | L'extension, l'appli ou app.raindrop.io, sur tous les appareils |
| Sens de la synchro | **Dans les deux sens** entre vos Firefox et le dépôt | **Vers le site seulement** : rien n'est écrit dans Raindrop |
| Description, statut, essais | Non : Firefox n'a pas de champ pour ça | Oui (note et tags) |
| Délai de mise en ligne | Immédiat : chaque synchro Floccus relance la publication | Moins d'une heure |
| Smartphone, PC pro | Non | Oui |

**Il n'y a pas de synchro entre Floccus et Raindrop.** Un favori ajouté dans Firefox n'apparaît pas dans Raindrop, et un lien ajouté dans Raindrop n'apparaît pas dans vos favoris Firefox. Les deux se rejoignent **uniquement sur le site**, au moment de la publication.

### Comment le site fusionne les deux

Les liens sont comparés par **adresse**. Le `www.`, le `/` final, l'`#ancre` et les majuscules sont ignorés.

| Cas | Résultat sur le site |
|---|---|
| Le lien est **dans les deux** | Une seule entrée, **à la place qu'elle a dans Firefox**, avec le **titre de Firefox**. La **description, le statut et les essais viennent de Raindrop** |
| Le lien n'est **que dans Raindrop** | Il est rangé dans le dossier **de même nom** que sa sous-collection (`Copilot` → `Copilot`, sans tenir compte des majuscules). Le dossier est créé s'il n'existe pas |
| Le lien n'est **que dans Floccus** | Il apparaît **sans description** et au statut « à tester » |
| Le lien porte le tag `privé` dans Raindrop | Il n'est pas pris dans Raindrop. **S'il est aussi dans Firefox, il reste publié** par Floccus : retirez-le aussi du dossier `IA` |

Les sous-collections de « Veille IA » correspondent donc aux sous-dossiers du dossier `IA` de Firefox. Gardez les **mêmes noms des deux côtés**, sinon un même thème apparaîtra en deux dossiers.

### Supprimer, déplacer, renommer

- **Supprimer un lien du site** : supprimez-le **des deux côtés**. S'il ne reste que dans Firefox ou que dans Raindrop, il reste publié.
- **Déplacer un lien qui est des deux côtés** : c'est la place dans Firefox qui compte.
- **Renommer un dossier** : renommez-le dans Firefox **et** dans Raindrop.

### Quelle organisation choisir ?

Vos 71 favoris Floccus ont été importés dans Raindrop, donc les deux sources contiennent aujourd'hui presque les mêmes liens.

**Option 1, recommandée : Raindrop seul.** C'est plus simple, et il n'y a plus rien à faire en double.
1. Dans `config.json`, remplacez `"source": "bookmarks.xbel"` par `"source": ""`. Le site n'utilise alors plus que Raindrop.
2. Dans Firefox, supprimez le profil Floccus : extension Floccus → profil → **Supprimer**. Vos favoris Firefox ne sont pas effacés.
3. Révoquez le jeton GitHub utilisé par Floccus : GitHub → Settings → Developer settings → Personal access tokens. Un jeton en écriture de moins.
4. Facultatif : supprimez `bookmarks.xbel` du dépôt, l'historique Git le garde de toute façon.

**Option 2 : garder les deux.**
- Floccus sert à enregistrer d'un clic depuis Firefox, comme un favori normal, et la mise en ligne est immédiate.
- Raindrop sert à tout le reste : smartphone, PC pro, descriptions, statuts et essais. Pour décrire ou noter un lien enregistré par Floccus, ajoutez la **même adresse** dans Raindrop avec sa note et ses tags : le site fusionne les deux.
- Pensez aux règles « supprimer et renommer des deux côtés » ci-dessus.

**Récupérer les liens Raindrop dans les favoris Firefox**, quelle que soit l'option : sur le site, **tout télécharger (.html)**, puis l'import dans Firefox. C'est une copie ponctuelle, pas une synchro.

## Consulter et partager

- **Le site** : https://david-bouyssel.github.io/veille-ia/. Il marche sur PC et sur téléphone, sans compte.
- **Les filtres** : les boutons de statut en haut de la liste. L'adresse change, on peut donc la partager :
  - liens à tester : https://david-bouyssel.github.io/veille-ia/#statut=a-tester
  - liens adoptés : https://david-bouyssel.github.io/veille-ia/#statut=adopte
- **Les favoris** : cochez des liens ou des dossiers, puis **Télécharger la sélection** pour obtenir un fichier à importer dans n'importe quel navigateur.
- **Pour vous** : l'appli ou app.raindrop.io montrent tout, liens privés compris.

---

## En cas de problème

| Symptôme | Cause probable et solution |
|---|---|
| Le lien n'est pas sur le site après une heure | Il n'est pas dans **Veille IA** (vérifiez la collection), il porte le tag `privé`, ou la publication a échoué : onglet **Actions** du dépôt, run « Publier » en rouge |
| Run « Publier » en rouge, message « Jeton Raindrop refusé » | Le jeton a été supprimé ou changé : créez-en un nouveau (README, étape 5) et mettez à jour le secret `RAINDROP_TOKEN` |
| Run en rouge, message « Collection Raindrop introuvable » | La collection n° `77985601` a été supprimée : indiquez le numéro de la nouvelle dans `config.json` (`raindrop.collection`). C'est le nombre à la fin de l'adresse `app.raindrop.io/my/…` |
| L'essai n'apparaît pas | La ligne doit **commencer** par `essai`, et ne pas être la 1re ligne de la note : la 1re ligne est la description |
| Le statut ne change pas | Vérifiez l'orthographe du tag (`testé`, `adopté`…). Accents, majuscules et `#` sont ignorés. Si plusieurs tags de statut sont posés, le plus avancé l'emporte |
| Un lien supprimé reste sur le site | Il est encore de l'autre côté (Firefox/Floccus ou Raindrop) : voir [Raindrop et Floccus](#raindrop-et-floccus) |
| Un même thème apparaît en deux dossiers | Le nom n'est pas le même dans Firefox et dans Raindrop (`Copilot` et `GitHub Copilot`, par exemple) : harmonisez les noms |
| Un lien apparaît en double | Normalement impossible : les liens de même adresse sont fusionnés, `www`, `/` final et `#ancre` ignorés. Si ça arrive, les deux adresses diffèrent vraiment (paramètres `?…`) : gardez-en une seule dans Raindrop |
| Plus de mise à jour automatique depuis longtemps | GitHub suspend les tâches planifiées après 60 jours sans commit : onglet **Actions** → **Publier** → **Enable workflow** |
