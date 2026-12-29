# Instructions for AI coding agents

This repo learns exposure and white balance from the photos a photographer already edited, then sets them on the rest of the wedding. You are working on someone's real photos. You cannot drive the Lightroom plug-in; you use the command line, `wae`, which works on RAW files with `.xmp` files next to them.

## Requirements

- Windows 10 or 11
- Either `wae.exe` from the [release ZIP](https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure/releases/latest) (`WeddingAutoExposure.lrplugin\engine\wae.exe`, no Python needed), or Python 3.12 or newer and:

  ```powershell
  py -3 -m venv .venv
  .venv\Scripts\python.exe -m pip install -r requirements.txt
  .venv\Scripts\python.exe WeddingAutoExposure.lrplugin\engine\cli.py --help
  ```

  Below, `wae` means either of the two.
- At least 10 photos the user edited, ideally 50, from every kind of light that day

## Workflow

1. Ask for the wedding folder and how the edited photos are marked (colour label text, for example `Red`).
2. Ask the user to select the whole wedding in Lightroom and press **Ctrl+S**, and wait for them to confirm. Without this, the `.xmp` files are missing or old, and reading them back can replace other settings in the catalog.
3. `wae learn "FOLDER" --label Red`. It does not change the photos. Report the average error it prints.
4. `wae apply "FOLDER" --dry-run`. It writes nothing. Summarise how many photos would change and the range of values.
5. After the user confirms: `wae apply "FOLDER"`.
6. Tell the user to select the photos in Lightroom, choose **Metadata → Read Metadata from Files**, and check the result.

Undo: `wae undo "FOLDER"`, then read the metadata again in Lightroom.

## Rules

- Never run `apply` without `--dry-run` before the user confirms.
- Never edit, move, rename or delete RAW, DNG or `.xmp` files yourself, and never open the Lightroom catalog (`.lrcat`).
- `wae` skips DNG files. For those, tell the user to use the plug-in inside Lightroom.
- Do not delete `%APPDATA%\WeddingAutoExposure`: undo needs `sidecars.json` in it.
- Do not upload photos or `.xmp` files, and do not put client names in issues or commits.
- If fewer than 10 edited photos are found, stop and explain. Do not drop `--label` to get past it: it would learn from photos the user may not have finished.
- It sets only exposure, temperature and tint. Do not promise a full edit.

## Editing this repo

- `engine/`: Python. `cli.py` is `wae`, `main.py` serves the plug-in. The `.lua` files are the plug-in.
- Tests need `requirements.txt` plus `lupa==2.9`: `python -B tests\test_engine.py`, `tests\test_cli.py`, `tests\test_plugin.py`.
- `build.ps1` runs the tests and builds the ZIP.
- The README exists in 9 languages. Change all of them together.
- `images/demo.gif` is a 10 to 15 second recording of real output. Record it again when the output changes.
- “More free tools” lists the author’s other public tools. When a new one is published, add it here, in all 9 languages.
