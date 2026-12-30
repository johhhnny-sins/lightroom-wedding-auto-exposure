<h1 align="center">Wedding Auto Exposure : exposition et balance des blancs par lot dans Lightroom Classic pour les photos de mariage</h1>

<p align="center"><img src="images/banner.png" alt="Wedding Auto Exposure : exposition et balance des blancs par lot dans Lightroom Classic pour les photos de mariage" width="100%"></p>

<div align="center">

[English](README.md) · [中文](README.zh-CN.md) · [हिन्दी](README.hi.md) · [Español](README.es.md) · [العربية](README.ar.md) · **Français** · [日本語](README.ja.md) · [한국어](README.ko.md) · [Română](README.ro.md)

</div>

Un plug-in gratuit qui apprend **l’exposition et la balance des blancs** à partir des photos déjà retouchées d’un mariage, puis les applique aux autres. Il fonctionne avec les RAW et DNG, sur votre PC, sans rien envoyer en ligne.

<p align="center">
<a href="../../releases/latest/download/WeddingAutoExposure.zip"><img src="https://img.shields.io/badge/T%C3%A9l%C3%A9charger_pour_Windows_%28ZIP%29-9A6420?style=for-the-badge&logo=windows&logoColor=white" alt="Télécharger pour Windows (ZIP)" height="46"></a>
&nbsp;
<a href="https://buy.stripe.com/5kQ8wQ01hbys7MVbGQ5wI01"><img src="https://img.shields.io/badge/Laisser_un_pourboire-635BFF?style=for-the-badge&logo=stripe&logoColor=white" alt="Laisser un pourboire" height="46"></a>
</p>

**Pourquoi celui-ci**

- **Apprend de ce mariage** : 10 à 50 photos retouchées suffisent
- **Privé** : rien n’est envoyé en ligne, même pour l’apprentissage
- **Gratuit, avec sa propre annulation** : fonctionne aussi en ligne de commande, sur des fichiers XMP

> [!NOTE]
> **Première version (0.1).** Essayez d’abord sur quelques photos. Chaque modification peut être annulée.

![Démonstration: Wedding Auto Exposure](images/demo.gif)

## Fonctionnement

![1. Edit 2. Learn 3. Apply](images/steps.png)

## Prérequis et dépendances

| Élément | Obligatoire ? | Détails |
|---|---|---|
| Windows 10 ou 11, 64 bits | Oui | Testé sous Windows 11 |
| Lightroom Classic | Pour le plug-in | L’auteur l’utilise avec la version 12.3. Il ne fonctionne pas dans la version cloud de Lightroom. |
| Photos RAW (capteur Bayer) ou DNG | Oui | Au moins 10 déjà retouchées par vous, 50 dans l’idéal |
| Fichiers XMP à côté des RAW | Pour `wae.exe` uniquement | À enregistrer depuis Lightroom avec **Ctrl+S** |
| Connexion Internet | Pour le téléchargement uniquement | Rien n’est envoyé en ligne |
| Python 3.12 ou plus récent, `rawpy`, `numpy`, `ExifRead` | Depuis les sources uniquement | `build.ps1` installe les bibliothèques de `requirements.txt`, ainsi que PyInstaller et `lupa` pour la compilation et les tests |

Le ZIP contient déjà tout le nécessaire : inutile d’installer Python.

## Installation

1. Téléchargez le ZIP et extrayez-le dans un dossier que vous ne déplacerez pas, par exemple `Documents`.
2. Dans Lightroom Classic : **File → Plug-in Manager → Add**, puis choisissez le dossier `WeddingAutoExposure.lrplugin`.
3. Les menus sont en anglais. Les fenêtres sont en anglais ou en roumain.

## Utilisation

1. Retouchez environ **50 photos** de tous les moments de la journée : préparatifs, cérémonie, extérieur, dîner, piste de danse. Au moins 10.
2. Sélectionnez-les, puis **Library → Plug-in Extras → Learn from this wedding**. Le plug-in indique son erreur sur des photos qu’il n’a pas vues.
3. Sélectionnez tout le mariage, puis **Apply exposure and white balance**. Les photos que vous avez retouchées sont ignorées.
4. Vérifiez le résultat. Corrigez ce qui ne va pas, puis relancez Learn et Apply : le résultat se rapproche.
5. Pas convaincu ? **Undo on selected photos** rétablit vos valeurs précédentes. Chaque photo reçoit aussi un instantané avant la première modification.

## Sans le plug-in : ligne de commande et XMP

Le ZIP contient aussi `wae.exe`. Il lit vos retouches dans les fichiers `.xmp` placés à côté des RAW et y écrit les nouvelles valeurs. Les RAW ne sont jamais modifiés.

1. Dans Lightroom, donnez un libellé de couleur aux photos retouchées, par exemple Red. Sélectionnez tout le mariage et appuyez sur **Ctrl+S** pour enregistrer les fichiers XMP.
2. Ouvrez PowerShell dans le dossier `WeddingAutoExposure.lrplugin\engine` et lancez :

   ```powershell
   .\wae.exe learn "D:\Weddings\June 14" --label Red
   .\wae.exe apply "D:\Weddings\June 14" --dry-run
   .\wae.exe apply "D:\Weddings\June 14"
   .\wae.exe undo  "D:\Weddings\June 14"
   ```

3. Dans Lightroom, sélectionnez les photos, puis **Metadata → Read Metadata from Files**.

- `--label` doit correspondre au texte du libellé dans votre Lightroom. Sans lui, toutes les photos dont l’exposition ou la balance des blancs a changé servent à l’apprentissage.
- Les DNG sont ignorés, car leurs réglages sont dans le fichier. Utilisez le plug-in pour eux.
- Enregistrez les XMP avant Apply. Une photo sans XMP reçoit un nouveau fichier avec ces seules valeurs, et sa lecture peut remplacer d’autres réglages du catalogue.

## Avec Claude Code, Codex ou une autre IA en ligne de commande

[`AGENTS.md`](AGENTS.md) (en anglais) explique à l’agent comment utiliser `wae` sans risque. Codex le lit automatiquement et Claude Code le charge par `CLAUDE.md`. Avec un autre outil, demandez-lui d’abord de lire `AGENTS.md`.

```powershell
git clone https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure
cd lightroom-wedding-auto-exposure
```

Lancez votre outil dans ce dossier, puis collez :

> Lis AGENTS.md. Mes photos de mariage sont dans D:\Weddings\June 14 et celles que j’ai retouchées portent le libellé Red. Apprends à partir de celles-ci, montre-moi d’abord une simulation et demande-moi mon accord avant d’écrire quoi que ce soit.

## Résultats

![0.65 → 0.42 → 0.33 → 0.32 → 0.29 → 0.27 EV](images/results.svg)

Avec 50 photos apprises, l’erreur moyenne d’exposition est passée de **0,65 EV à 0,29 EV**, et 64 % des photos étaient à 0,3 EV ou moins de la retouche finale.

La balance des blancs s’apprend uniquement sur le même mariage, car une règle générale n’apportait rien. Avec 50 photos, l’erreur moyenne a baissé de 28 % par rapport à As Shot. Les photos prises sous une lumière jamais corrigée restent en As Shot.

## Conçu pour les mariages et les baptêmes

Cérémonies orthodoxes et catholiques, églises sombres, lumière de fenêtre, extérieur, dîner et piste de danse, sans flash, avec un ou plusieurs. Montrez-lui quelques photos de chaque lumière et il les suit.

| Lumière | Photos | Non retouchées | Après 50 photos |
|---|--:|--:|--:|
| Avec flash | 960 | 0,77 | **0,27** |
| Sans flash | 699 | 0,50 | **0,30** |
| Baptême × 2 | 340 | 0,95 | **0,29** |

Erreur moyenne d’exposition, en EV. L’appareil indique seulement qu’un flash s’est déclenché, pas combien.

## Comparaison avec Aftershoot

J’ai testé Aftershoot et une version antérieure de ce plug-in sur plusieurs mariages. Pour l’exposition et la balance des blancs, **j’ai trouvé le mien plus fiable**, car il apprend la lumière du mariage en cours. C’est mon expérience de photographe, pas un test indépendant.

|  | Ce plug-in | Aftershoot Edit |
|---|---|---|
| **Prix** | Gratuit, code fourni | À partir de 30 $ par mois |
| **Photos pour apprendre votre style** | 10, idéalement 50, du mariage en cours | De 2 500 à 5 000 pour un profil Professional, aucune pour un profil Instant |
| **Ce qui est réglé** | Exposition, température, teinte | Retouche complète, plus recadrage, redressement et masques |
| **Tri et retouche beauté** | Non | Oui, dans d’autres formules |
| **Compatible avec** | Lightroom Classic ou fichiers XMP | Lightroom, Capture One et autres |
| **Système** | Windows ; Mac non testé | Windows et Mac |
| **Les photos restent sur votre ordinateur** | Oui | Oui pendant la retouche ; le profil Professional se crée en ligne |

Choisissez Aftershoot si vous voulez le tri, la retouche beauté ou une retouche complète dans une seule application. Les informations sur Aftershoot viennent de ses pages de [tarifs](https://aftershoot.com/pricing/) et d’[aide](https://support.aftershoot.com/en/articles/9189902-how-to-build-your-first-professional-ai-profile), consultées le 27 décembre 2026.

## Le coût de 1 000 photos

| Outil | Prix |
|---|---|
| **Ce plug-in** | **$0** |
| [Imagen AI](https://imagen-ai.com/pricing) | 50 $ ; les 1 000 premières retouches sont gratuites |
| [Aftershoot Edit](https://aftershoot.com/pricing/) | À partir de 30 $ par mois |

Vérifié le 30 décembre 2026. Imagen : paiement à l’usage, 0,05 $ par photo. Son minimum mensuel de 7 $ s’ajoute à votre crédit. Imagen et Aftershoot font une retouche complète ; ce plug-in règle uniquement l’exposition et la balance des blancs.

## Ce qui a été testé

| | |
|---|---|
| Prédiction | 1 659 photos retouchées de 8 mariages, un seul photographe, boîtiers Nikon. Le résultat peut varier avec votre style et votre boîtier. |
| Moteur Windows | Learn et Apply sur de vrais fichiers DNG, environ 0,3 seconde par photo la première fois |
| Menus, fenêtres, Undo | Tests automatiques avec un Lightroom simulé. Learn, Apply et Undo ont aussi été testés par l’auteur dans le vrai Lightroom Classic. |
| Ligne de commande | Learn, Apply et Undo sur 62 vrais fichiers NEF avec XMP. **La relecture du résultat dans Lightroom n’est pas encore testée.** |
| Mac | Non testé. Nécessite Python et une installation depuis les sources. |

## Bon à savoir

- Seuls Exposure, Temperature et Tint changent. Le reste de votre retouche est conservé.
- Votre œil reste nécessaire : vérifiez les silhouettes et les photos artistiques.
- Les JPEG sont ignorés, tout comme les RAW de capteurs non Bayer, par exemple Fujifilm X-Trans.
- Ce qui est appris reste dans `%APPDATA%\WeddingAutoExposure`. Une mise à jour du plug-in ne l’efface pas.
- `engine.exe` n’est pas signé : Windows peut afficher un avertissement. Vous pouvez lire le code ici ou le compiler vous-même.

## Questions fréquentes

**Mes photos sont-elles envoyées en ligne ?** Non. Tout se passe sur votre PC.

**Mes fichiers RAW sont-ils modifiés ?** Non. Le plug-in change les réglages dans le catalogue Lightroom et `wae.exe` n’écrit que des fichiers `.xmp`.

**Quelle différence avec le bouton Auto de Lightroom ?** Auto ignore comment vous avez retouché ce mariage. Le plug-in apprend des photos que vous avez déjà corrigées.

**Fonctionne-t-il avec la version cloud de Lightroom ou sur téléphone ?** Non, seulement avec Lightroom Classic.

**Le message « Only 4 edited photos found, at least 10 are needed » s’affiche.** Sélectionnez vos photos retouchées dans Lightroom, appuyez sur **Ctrl+S**, puis relancez `learn`. Si vous utilisez `--label`, vérifiez qu’il correspond au texte de votre libellé.

**Puis-je revenir en arrière ?** Oui, avec **Undo on selected photos** ou `wae.exe undo`.

## Installer depuis les sources

Nécessite Python 3.12 ou plus récent.

```powershell
git clone https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure
cd lightroom-wedding-auto-exposure
powershell -ExecutionPolicy Bypass -File build.ps1
```

→ `build\zip\WeddingAutoExposure.lrplugin`

## D’autres outils gratuits

- [SD Archive](https://github.com/johhhnny-sins/sd-archive/blob/main/README.fr.md): Copie les cartes SD sur deux disques et vérifie chaque fichier
- [RAW Cleanup](https://github.com/johhhnny-sins/raw-cleanup/blob/main/README.fr.md): Trouve les photos RAW jamais exportées et les met de côté
- [Photo Archive Shrinker](https://github.com/johhhnny-sins/photo-archive-shrinker/blob/main/README.fr.md): Réduit les photos JPG livrées à environ un tiers, avec annulation
- [Android Photo Backup](https://github.com/johhhnny-sins/android-photo-backup/blob/main/README.fr.md): Copie les photos d’un téléphone Android vers un PC en USB, avec vérification
- [Debloat Android](https://github.com/johhhnny-sins/debloat-android/blob/main/README.fr.md): Désactive les applications inutiles d’Android via ADB, sans root, réversible
- [Debloat LG TV](https://github.com/johhhnny-sins/debloat-lg-tv/blob/main/README.fr.md): Libère de la mémoire sur un téléviseur LG webOS rooté
- [Live Radio Translator](https://github.com/johhhnny-sins/live-radio-translator/blob/main/README.fr.md): Transforme la radio étrangère en texte sur votre PC, avec un serveur MCP pour Claude
- [WordPress Git Backup](https://github.com/johhhnny-sins/wordpress-git-backup/blob/main/README.fr.md): Garde dans Git l’historique de vos pages et articles WordPress

## Contribuer

Indiquez dans une [issue](../../issues) votre boîtier, votre version de Lightroom et les deux valeurs EV affichées après Learn. Merci de ne pas publier de photos de clients.

Une question ou une idée ? Écrivez dans [Discussions](../../discussions).

## Licence

[PolyForm Noncommercial 1.0.0](LICENSE). Gratuit, y compris pour vos propres prestations photo et vidéo payantes. Pour le vendre, le proposer comme service ou l’intégrer à un produit commercial, demandez d’abord dans une [issue](../../issues). Certaines idées viennent de [Calotype](https://github.com/tobiashaas/Calotype) ; voir [NOTICE](NOTICE). Projet indépendant, sans lien avec Adobe.

La bannière utilise deux photos de Pixabay ([photo principale](https://pixabay.com/photos/marriage-bride-romance-bridal-gown-4507708/), [pouce levé](https://pixabay.com/photos/hand-finger-like-arm-thumbs-up-5983039/)), qui restent soumises à la [licence de contenu Pixabay](https://pixabay.com/service/license-summary/).
