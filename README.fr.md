<h1 align="center">Wedding Auto Exposure pour Lightroom Classic</h1>

<p align="center"><img src="images/banner.svg" alt="Wedding Auto Exposure pour Lightroom Classic" width="100%"></p>

<div align="center">

[English](README.md) · [中文](README.zh-CN.md) · [हिन्दी](README.hi.md) · [Español](README.es.md) · [العربية](README.ar.md) · **Français** · [日本語](README.ja.md) · [한국어](README.ko.md) · [Română](README.ro.md)

</div>

Un plug-in gratuit qui apprend **l’exposition et la balance des blancs** à partir des photos déjà retouchées d’un mariage, puis les applique aux autres. Il fonctionne avec les RAW et DNG, sur votre PC, sans rien envoyer en ligne.

<p align="center">
<a href="../../releases/latest/download/WeddingAutoExposure.zip"><img src="https://img.shields.io/badge/T%C3%A9l%C3%A9charger_pour_Windows_%28ZIP%29-9A6420?style=for-the-badge&logo=windows&logoColor=white" alt="Télécharger pour Windows (ZIP)" height="46"></a>
&nbsp;
<a href="https://ko-fi.com/johhhnnysins"><img src="https://img.shields.io/badge/Offrez--moi_un_caf%C3%A9-FF5E5B?style=for-the-badge&logo=ko-fi&logoColor=white" alt="Offrez-moi un café" height="46"></a>
</p>

> [!NOTE]
> **Première version (0.1).** Essayez d’abord sur quelques photos. Chaque modification peut être annulée.

## Fonctionnement

![1. Edit 2. Learn 3. Apply](images/steps.svg)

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

## Résultats

![0.65 → 0.42 → 0.33 → 0.32 → 0.29 → 0.27 EV](images/results.svg)

Avec 50 photos apprises, l’erreur moyenne d’exposition est passée de **0,65 EV à 0,29 EV**, et 64 % des photos étaient à 0,3 EV ou moins de la retouche finale.

La balance des blancs s’apprend uniquement sur le même mariage, car une règle générale n’apportait rien. Avec 50 photos, l’erreur moyenne a baissé de 28 % par rapport à As Shot. Les photos prises sous une lumière jamais corrigée restent en As Shot.

## Ce qui a été testé

| | |
|---|---|
| Prédiction | 1 659 photos retouchées de 8 mariages, un seul photographe, boîtiers Nikon. Le résultat peut varier avec votre style et votre boîtier. |
| Moteur Windows | Learn et Apply sur de vrais fichiers DNG, environ 0,3 seconde par photo la première fois |
| Menus, fenêtres, Undo | Tests automatiques avec un Lightroom simulé. **Pas encore exécuté dans le vrai Lightroom Classic.** |
| Mac | Non testé. Nécessite Python et une installation depuis les sources. |

## Bon à savoir

- Seuls Exposure, Temperature et Tint changent. Le reste de votre retouche est conservé.
- Votre œil reste nécessaire : vérifiez les silhouettes et les photos artistiques.
- Les JPEG sont ignorés, tout comme les RAW de capteurs non Bayer, par exemple Fujifilm X-Trans.
- Ce qui est appris reste dans `%APPDATA%\WeddingAutoExposure`. Une mise à jour du plug-in ne l’efface pas.
- `engine.exe` n’est pas signé : Windows peut afficher un avertissement. Vous pouvez lire le code ici ou le compiler vous-même.

## Installer depuis les sources

Nécessite Python 3.12 ou plus récent.

```powershell
git clone https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure
cd lightroom-wedding-auto-exposure
powershell -ExecutionPolicy Bypass -File build.ps1
```

→ `build\zip\WeddingAutoExposure.lrplugin`

## Contribuer

Indiquez dans une [issue](../../issues) votre boîtier, votre version de Lightroom et les deux valeurs EV affichées après Learn. Merci de ne pas publier de photos de clients.

## Licence

[MIT](LICENSE). Certaines idées viennent de [Calotype](https://github.com/tobiashaas/Calotype) ; voir [NOTICE](NOTICE). Projet indépendant, sans lien avec Adobe.
