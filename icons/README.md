# Icon Sheet (T3X) Directory

This directory contains the icon sprite sheet shipped with the UniStore.

---

## Files

- `pinky-store.t3x` — generated icon sheet (tex3ds-compatible, RGBA8888,
  512x512 atlas, 36 icons at 48x48, no compression)
- `icons/` — the 48x48 source PNGs, one per app

---

## Icon index mapping (revision 2)

The index of each icon equals its position in the `ICONS` list in
[`tools/build_store.py`](../tools/build_store.py):

| Index | Source PNG | Used by |
|-------|------------|---------|
| 0 | 3dscontroller.png | 3DSController |
| 1 | 3dsident.png | 3DSident |
| 2 | 3dshell.png | 3DShell |
| 3 | 3hs.png | hShop (3hs) |
| 4 | anemone3ds.png | Anemone3DS |
| 5 | bootntr.png | BootNTR Selector |
| 6 | checkpoint.png | Checkpoint |
| 7 | cthulhu.png | Cthulhu |
| 8 | ctrmus.png | ctrmus |
| 9 | daedalusx64.png | DaedalusX64-3DS |
| 10 | dsp1.png | DSP1 |
| 11 | fastplaycoin.png | FastPlayCoin |
| 12 | fbi.png | FBI |
| 13 | fbireloaded.png | FBI Reloaded |
| 14 | firmmux.png | FirmMux |
| 15 | fourthtube.png | FourthTube |
| 16 | ftpd.png | FTPD |
| 17 | gameyob.png | GameYob |
| 18 | godmode9.png | GodMode9 |
| 19 | gytb.png | GYTB |
| 20 | hbl.png | Homebrew Launcher |
| 21 | jksm.png | JKSM |
| 22 | level256.png | Level256 Installer |
| 23 | limeplayer.png | LimePlayer3DS |
| 24 | lumaupdater.png | Luma3DS Updater |
| 25 | mgba.png | mGBA |
| 26 | nimbus.png | Pretendo (Nimbus) |
| 27 | notepad3ds.png | Notepad3DS |
| 28 | notifymii.png | NotifyMii |
| 29 | picodrive.png | PicoDrive for 3DS |
| 30 | pomegranate.png | Pomegranate |
| 31 | quickreboot.png | Quick Reboot |
| 32 | recovery.png | Recovery Tool 3DS |
| 33 | retroarch.png | RetroArch |
| 34 | satellazone.png | SatellaZone |
| 35 | snes9x.png | Snes9x for 3DS |
| 36 | storefront.png | 3DS Storefront |
| 37 | thenaya.png | Thenaya |
| 38 | tikdevil.png | TIKdevil |
| 39 | tiksweep.png | tikSweep |
| 40 | tinyformat.png | TinyFormat |
| 41 | twilightmenu.png | TWiLight Menu++ |
| 42 | univup.png | Universal-Updater |
| 43 | updatesuppressor.png | UpdateSuppressor |
| 44 | vice3ds.png | vice3DS |
| 45 | videoplayer.png | Video Player for 3DS |
 the sheet

```bash
pip install pillow
python tools/build_store.py
```

The generator produces the same layout tex3ds's `--atlas -f rgba -z auto`
would produce (sub-image UVs in a 512x512 power-of-two atlas, Morton-swizzled
8x8 tiles, ABGR byte order, single uncompressed payload).

---

## Icon requirements

- 48x48 PNG (RGBA, transparent background recommended)
- Named exactly like the app key used in `ICONS` (lowercase, no spaces)

---

## Resources

- [Universal-Updater Wiki — Sprite sheet](https://github.com/Universal-Team/Universal-Updater/wiki/Sprite-sheet)
- [tex3ds](https://github.com/devkitPro/tex3ds)

---

**Created by pinkythegawd (MikePinku)**
