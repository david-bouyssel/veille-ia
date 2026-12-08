# Veille IA

Liens et textes intéressants sur l'IA, triés par dossier, avec le suivi de ce que j'ai testé.

**Site : https://david-bouyssel.github.io/veille-ia/**. Parcourez l'arborescence, cochez des dossiers ou des liens, puis téléchargez un fichier de favoris à importer dans Firefox, Chrome, Edge, Opera, Brave, Vivaldi ou Safari.

📖 **Mode d'emploi au quotidien** (ajouter un lien et noter un essai depuis un PC, l'appli Raindrop ou le navigateur d'un smartphone) : [docs/utilisation.md](docs/utilisation.md).

## Fonctionnement

```
PC pro, PC perso, Android ─► Raindrop.io (collection « Veille IA »)
                                   │ API en lecture, toutes les heures
Firefox 1 ⇄ Floccus ⇄ ce dépôt (bookmarks.xbel + textes/) ⇄ Floccus ⇄ Firefox 2
                              │
                     GitHub Action « Publier » (à chaque push + toutes les heures)
                              ├─ site : arborescence, recherche, export à la carte
                              ├─ exports/tout.html : tous les favoris
                              └─ exports/<dossier>.html : un fichier par dossier
```

- **Raindrop.io** (facultatif, recommandé) : la saisie au quotidien depuis n'importe quel appareil, avec description, statut et essais. Voir « Ajouter des liens avec Raindrop ».
- `bookmarks.xbel` : écrit par Floccus. C'est la source de vérité, ne pas l'éditer à la main pendant qu'une synchro tourne.
- `textes/*.md` : vos citations et notes, rattachées à un favori par son URL.
- `config.json` : titre, description, lien du dépôt, nom du fichier de favoris.
- `scripts/raindrop.py` : lit la collection Raindrop et écrit `raindrop.json` (jamais commité).
- `scripts/build.py` : génère le site (Python 3, bibliothèque standard uniquement). Un lien présent à la fois dans Floccus et dans Raindrop n'apparaît qu'une fois.
- `tests/` : tests sans réseau, lancés par l'Action avant chaque publication.
- `site/` : la page web (HTML, CSS, JS sans dépendance).
- `exemple/bookmarks.xbel` : données d'exemple, utilisées tant que `bookmarks.xbel` n'existe pas.

## Mise en place

### 1. Le dépôt

1. Poussez ce dossier dans un nouveau dépôt GitHub **public**, par exemple `veille-ia`, branche `main`.
2. Dans le dépôt : **Settings → Pages → Build and deployment → Source : GitHub Actions**.
3. Si vous forkez ce dépôt, remplacez `david-bouyssel` par votre compte dans `config.json` et dans ce README.
4. Onglet **Actions** : le workflow « Publier » tourne et publie le site avec les données d'exemple.

### 2. Le token pour Floccus

**Settings du compte → Developer settings → Personal access tokens → Fine-grained tokens → Generate new token** :

- *Repository access* : **Only select repositories** → `veille-ia` uniquement.
- *Permissions* : **Contents : Read and write**. Rien d'autre.
- Choisissez une date d'expiration et notez-la.

> ⚠️ Ce token donne accès en écriture au dépôt. Ne le partagez pas, ne le mettez jamais dans un fichier du dépôt.

### 3. Floccus dans chaque Firefox

Installez [Floccus](https://addons.mozilla.org/firefox/addon/floccus/), puis **Ajouter un profil → Git** :

| Champ | Valeur |
|---|---|
| URL du dépôt | `https://github.com/david-bouyssel/veille-ia.git` |
| Branche | `main` |
| Fichier | `bookmarks.xbel` (à la racine) |
| Utilisateur | votre identifiant GitHub |
| Mot de passe | le token de l'étape 2 |
| Dossier local | votre dossier de favoris `IA` uniquement |

Faites la même chose sur le second Firefox, avec le même dépôt, la même branche et le même fichier. Floccus fusionne les ajouts des deux côtés.

> ⚠️ **Tout ce que Floccus synchronise devient public.** Pointez-le sur le seul dossier `IA`, jamais sur la racine de vos favoris.

Si votre version de Floccus écrit du HTML plutôt que du XBEL, changez `"source"` dans `config.json` (par exemple `bookmarks.html`). Le script reconnaît les deux formats.

### 4. Organiser

- Les **sous-dossiers** du dossier `IA` deviennent les catégories du site, à toute profondeur.
- La **description** d'un favori (si votre navigateur ou Floccus la conserve) s'affiche sous le lien.
- Pour un **texte** ou une citation, créez `textes/un-nom.md` (via l'interface GitHub, bouton *Add file*) :

  ```markdown
  ---
  url: https://adresse-exacte-du-favori
  titre: À retenir
  date: 2026-11-10
  ---
  Votre note.

  > Une citation, en commençant la ligne par >.
  ```

  Le texte s'attache au favori de même URL. Sans favori correspondant, il apparaît dans « Textes sans favori ».

## Ajouter des liens avec Raindrop

Aucun accès à GitHub n'est nécessaire sur le téléphone ni sur le PC pro.

### Mise en place (une fois)

1. Créez un compte sur [raindrop.io](https://raindrop.io). L'idéal est un **compte dédié à la veille**, car le jeton donne accès à tout le compte. Activez la double authentification.
2. Créez une collection **Veille IA**, puis des sous-collections pour les dossiers (Copilot, How to prompt…). Le nom de la collection se règle dans `config.json` (`raindrop.collection`, nom ou id).
3. Importez les favoris existants : téléchargez `exports/tout.html` depuis le site, puis dans Raindrop *Settings → Import bookmarks*. Déplacez ensuite les dossiers importés dans **Veille IA**.
4. Installez Raindrop sur chaque appareil :
   - **Android** : l'appli Raindrop.io (Play Store). Ajout depuis n'importe quelle appli avec *Partager → Raindrop.io*.
   - **PC perso et PC pro** : l'extension Raindrop pour votre navigateur. Si le PC pro n'autorise pas les extensions, utilisez [app.raindrop.io](https://app.raindrop.io) dans le navigateur. Vérifiez au préalable la charte informatique de votre employeur.
5. Créez un jeton : [app.raindrop.io/settings/integrations](https://app.raindrop.io/settings/integrations) → *Create new app* → ouvrez l'appli → **Create test token**.
6. Dans le dépôt GitHub : **Settings → Secrets and variables → Actions → New repository secret**, nommé `RAINDROP_TOKEN`, avec le jeton comme valeur.
7. Onglet **Actions** → « Publier » → *Run workflow* pour une première publication.

Ensuite, le site se met à jour toutes les heures. Pour l'avoir tout de suite, lancez *Run workflow*. Sans secret, rien ne change : le site se construit avec Floccus seul.

### Conventions de saisie

| Je veux noter… | Dans Raindrop |
|---|---|
| Le dossier | La sous-collection de **Veille IA** |
| La description | La **1re ligne de la note**. Sans note, la description de la page récupérée par Raindrop est utilisée |
| Le statut | Un **tag** : `à-tester` (par défaut), `en-cours`, `testé`, `adopté`, `abandonné`. Le `#`, les accents et les majuscules sont ignorés |
| Un essai | Une ligne de la note qui commence par **`essai`**, par exemple `essai 2026-12-08 · Copilot CLI (PC pro) · 4/5 · marche, lent derrière le proxy`. Format : date · outil · note/5 · résultat, chaque champ étant facultatif. Séparateurs `·` ou `\|`. La date peut aussi s'écrire `08/12` ou `08/12/2026` |
| D'autres remarques | Les autres lignes de la note, affichées dans un bloc « Notes » repliable |
| Une citation | Un **surlignage** (highlight) dans Raindrop |
| Un lien à garder pour moi | Le tag **`privé`** : le lien n'est jamais publié |

Exemple de note :

```
Atelier pas à pas, très complet pour démarrer
essai 02/12 · VS Code (PC perso) · 5/5 · parfait, 2h
essai 05/12 · PC pro · 3/5 · bloqué par le proxy à l'étape 4
```

Sur le site, chaque lien affiche un badge de statut, sa meilleure note et l'historique de ses essais. Les boutons de statut filtrent la liste, et l'adresse se partage :

- file des liens à tester : `https://david-bouyssel.github.io/veille-ia/#statut=a-tester`
- liens adoptés : `https://david-bouyssel.github.io/veille-ia/#statut=adopte`

Pour un compte rendu d'essai long, créez `textes/un-nom.md` avec `type: essai` dans l'en-tête.

### Sécurité

- ⚠️ **Tout ce qui est dans la collection Veille IA est publié, notes et essais compris.** N'y mettez rien de confidentiel (informations internes à l'employeur, URL d'intranet…). Utilisez le tag `privé` ou une autre collection.
- Le jeton Raindrop n'est stocké que dans les secrets GitHub. Il n'est jamais écrit dans un fichier ni affiché dans les journaux. Le script fait uniquement des lectures.
- Les secrets ne sont pas transmis aux forks ni aux pull requests : l'Action ne tourne que sur `main`, à l'heure et à la demande.
- En cas de doute, supprimez le jeton dans Raindrop et créez-en un nouveau, puis mettez à jour le secret.
- GitHub suspend les tâches planifiées d'un dépôt public après 60 jours sans commit. Les synchros Floccus suffisent à l'éviter. Sinon, réactivez le workflow dans l'onglet Actions.
- Si vous abandonnez Floccus, mettez `"source": ""` dans `config.json` : Raindrop devient la seule source.

## Récupérer les favoris (pour tout le monde)

- **À la carte** : sur le site, cochez puis *Télécharger la sélection*.
- **Un dossier entier** : lien *↓ .html* à côté de chaque dossier.
- **Tout** : `https://david-bouyssel.github.io/veille-ia/exports/tout.html`.

Puis importez le fichier dans le navigateur. Les instructions par navigateur sont en bas du site. L'import crée un dossier séparé et ne touche pas aux favoris existants.

Pour suivre les mises à jour automatiquement, il faut Floccus : faites un *fork* du dépôt avec votre propre token, et choisissez la stratégie de synchro à sens unique (« toujours annuler les changements locaux »). La lecture d'un dépôt public sans token n'est pas documentée par Floccus.

## Tester en local

```bash
python -m unittest discover tests
RAINDROP_TOKEN=votre-jeton python scripts/raindrop.py   # facultatif
python scripts/build.py --out _site
python -m http.server 8000 --directory _site
```

Puis ouvrez http://localhost:8000.
