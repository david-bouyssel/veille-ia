# Veille IA

Liens et textes intéressants sur l'IA, triés par dossier, avec le suivi de ce que j'ai testé.

**Site : https://david-bouyssel.github.io/veille-ia/**. Parcourez l'arborescence, filtrez par statut, cochez des dossiers ou des liens, puis téléchargez un fichier de favoris à importer dans Firefox, Chrome, Edge, Opera, Brave, Vivaldi ou Safari.

📖 **Mode d'emploi au quotidien** : [docs/utilisation.md](docs/utilisation.md)
- [Comment ça se synchronise](docs/utilisation.md#comment-ça-se-synchronise)
- [Le mémo de saisie](docs/utilisation.md#le-mémo-de-saisie-le-même-partout) : description, statut, essais, tag `privé`
- Ajouter un lien et noter un essai :
  - [depuis le navigateur d'un PC](docs/utilisation.md#1-depuis-le-navigateur-dun-pc) ;
  - [depuis un smartphone, avec l'appli Raindrop](docs/utilisation.md#2-depuis-un-smartphone-avec-lapplication-raindrop) ;
  - [depuis un smartphone, avec le navigateur seul](docs/utilisation.md#3-depuis-un-smartphone-avec-le-navigateur-seul).
- [Consulter et partager](docs/utilisation.md#consulter-et-partager)
- [Entretien automatique (Garder actif)](docs/utilisation.md#entretien-automatique-garder-actif)
- [En cas de problème](docs/utilisation.md#en-cas-de-problème)

## Fonctionnement

```
PC pro, PC perso, smartphone ─► Raindrop.io (collection « Veille IA »)
                                       │ API en lecture seule, toutes les heures
                                       ▼
                     GitHub Action « Publier » (toutes les heures, à chaque push, ou à la demande)
                              ├─ site : arborescence, recherche, filtres par statut, essais
                              ├─ exports/tout.html : tous les favoris
                              └─ exports/<dossier>.html : un fichier par dossier
```

- **Raindrop.io** est la seule source des liens. On y saisit depuis n'importe quel appareil la description, le statut et les essais. Aucun accès à GitHub n'est nécessaire pour ajouter un lien.
- `config.json` : titre, description, lien du dépôt et collection Raindrop (`raindrop.collection`, ici l'id `77985601`).
- `scripts/raindrop.py` : lit la collection Raindrop et écrit `raindrop.json` (jamais commité).
- `scripts/build.py` : génère le site (Python 3, bibliothèque standard uniquement).
- `textes/*.md` (facultatif) : comptes rendus longs, rattachés à un lien par son URL (voir plus bas).
- `tests/` : tests sans réseau, lancés par l'Action avant chaque publication.
- `.github/workflows/garder-actif.yml` : commit automatique quand le dépôt est inactif depuis 30 jours, pour que GitHub ne suspende pas la mise à jour horaire. Voir [Mise à jour automatique et inactivité](#mise-à-jour-automatique-et-inactivité) et le [guide](docs/utilisation.md#entretien-automatique-garder-actif).
- `site/` : la page web (HTML, CSS, JS sans dépendance).
- `exemple/bookmarks.xbel` : données d'exemple, affichées seulement si Raindrop n'est pas configuré.
- `bookmarks.xbel` : ancien fichier de favoris, conservé pour l'historique. Il n'est plus lu (`"source": ""` dans `config.json`).

## Mise en place (une fois)

### 1. Le dépôt et GitHub Pages

1. Le dépôt doit être **public**, branche `main`.
2. Dans le dépôt : **Settings → Pages → Build and deployment → Source : GitHub Actions**.
3. Si vous forkez ce dépôt, remplacez `david-bouyssel` par votre compte dans `config.json` et dans ce README.

### 2. Raindrop

1. Créez un compte sur [raindrop.io](https://raindrop.io). L'idéal est un **compte dédié à la veille**, car le jeton donne accès à tout le compte. Activez la double authentification.
2. Créez une collection **Veille IA**, puis des sous-collections pour les dossiers du site (Copilot, How to prompt…).
3. Indiquez la collection dans `config.json` → `raindrop.collection`. Utilisez de préférence son **id**, le nombre à la fin de l'adresse `app.raindrop.io/my/…` : il reste valable même si vous renommez la collection, et il évite toute confusion avec une collection du même nom.
4. Installez Raindrop sur chaque appareil :
   - **Smartphone** : l'appli Raindrop.io (Play Store ou App Store). Ajout depuis n'importe quelle appli avec *Partager → Raindrop.io*. Voir le [guide](docs/utilisation.md#2-depuis-un-smartphone-avec-lapplication-raindrop), et l'[usage sans l'appli](docs/utilisation.md#3-depuis-un-smartphone-avec-le-navigateur-seul), depuis le navigateur seul.
   - **PC perso et PC pro** : l'extension Raindrop pour votre navigateur. Si le PC pro n'autorise pas les extensions, utilisez [app.raindrop.io](https://app.raindrop.io) dans le navigateur. Vérifiez au préalable la charte informatique de votre employeur. Voir le [guide](docs/utilisation.md#1-depuis-le-navigateur-dun-pc).

### 3. Le jeton Raindrop

1. Créez un jeton : [app.raindrop.io/settings/integrations](https://app.raindrop.io/settings/integrations) → *Create new app* → ouvrez l'appli → **Create test token**.
2. Dans le dépôt GitHub : **Settings → Secrets and variables → Actions → New repository secret**, nommé `RAINDROP_TOKEN`, avec le jeton comme valeur.
3. Onglet **Actions** → « Publier » → *Run workflow* pour une première publication.

Ensuite, le site se met à jour toutes les heures. Pour l'avoir tout de suite, lancez *Run workflow*.

## Conventions de saisie dans Raindrop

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

Le [mémo de saisie](docs/utilisation.md#le-mémo-de-saisie-le-même-partout) du guide reprend ces conventions, avec le cycle de vie d'un lien. Le guide complet, appareil par appareil, est dans [docs/utilisation.md](docs/utilisation.md).

### Comptes rendus longs (facultatif)

Pour un compte rendu d'essai détaillé, créez `textes/un-nom.md` depuis l'interface GitHub (bouton *Add file*) :

```markdown
---
url: https://adresse-exacte-du-lien
titre: Mon essai complet
date: 2026-12-08
type: essai
---
Ce que j'ai fait, ce que j'en retiens.

> Une citation, en commençant la ligne par >.
```

Le texte s'attache au lien de même adresse ; `www.`, le `/` final et l'`#ancre` sont ignorés. S'il n'y a aucun lien correspondant, le texte apparaît dans « Textes sans favori ».

## Sécurité

- ⚠️ **Tout ce qui est dans la collection Veille IA est publié, notes et essais compris.** N'y mettez rien de confidentiel (informations internes à l'employeur, URL d'intranet…). Utilisez le tag `privé` ou une autre collection.
- Le jeton Raindrop n'est stocké que dans les secrets GitHub. Il n'est jamais écrit dans un fichier ni affiché dans les journaux. Le script fait uniquement des lectures.
- Les secrets ne sont pas transmis aux forks ni aux pull requests : l'Action ne tourne que sur `main`, à l'heure et à la demande.
- Chaque job n'a que les permissions dont il a besoin, et les actions GitHub sont épinglées par SHA.
- En cas de doute, supprimez le jeton dans Raindrop et créez-en un nouveau, puis mettez à jour le secret.

### Mise à jour automatique et inactivité

GitHub suspend les tâches planifiées d'un dépôt public **après 60 jours sans commit**. Comme les liens arrivent par Raindrop, le dépôt peut rester longtemps sans commit. Le workflow **« Garder actif »** s'en charge :

- il vérifie **chaque lundi** la date du dernier commit ;
- si elle a **30 jours ou plus**, il écrit la date du jour dans `.github/activite.txt` et le commite au nom de `github-actions[bot]`. Sinon, il ne fait rien ;
- il y a donc au plus un commit par mois environ, et seulement quand le dépôt est inactif ;
- c'est le **seul** workflow qui peut écrire dans le dépôt, et il ne modifie que ce fichier. « Publier » reste en lecture seule.

Pour le tester : onglet **Actions** → « Garder actif » → *Run workflow*, puis cochez « forcer » pour commiter même si le dernier commit est récent.

Si un workflow apparaît quand même désactivé (bandeau dans l'onglet **Actions**, ou e-mail de GitHub) : ouvrez-le, puis **Enable workflow**.

Plus de détails : [Entretien automatique (Garder actif)](docs/utilisation.md#entretien-automatique-garder-actif) et [En cas de problème](docs/utilisation.md#en-cas-de-problème) dans le guide.

## Récupérer les favoris (pour tout le monde)

- **À la carte** : sur le site, cochez puis *Télécharger la sélection*.
- **Un dossier entier** : lien *↓ .html* à côté de chaque dossier.
- **Tout** : `https://david-bouyssel.github.io/veille-ia/exports/tout.html`.

Puis importez le fichier dans le navigateur. Les instructions par navigateur sont en bas du site. L'import crée un dossier séparé et ne touche pas aux favoris existants. Pour une mise à jour, supprimez l'ancien dossier puis réimportez.

## Tester en local

```bash
python -m unittest discover tests
RAINDROP_TOKEN=votre-jeton python scripts/raindrop.py
python scripts/build.py --out _site
python -m http.server 8000 --directory _site
```

Puis ouvrez http://localhost:8000. Sans jeton, le site est construit avec les données d'exemple.
