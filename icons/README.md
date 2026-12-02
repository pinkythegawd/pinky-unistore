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
| 0 | anemone3ds.png | Anemone3DS |
| 1 | 3dscontroller.png | 3DSController |
| 2 | 3dsident.png | 3DSident |
| 3 | 3dshell.png | 3DShell |
| 4 | bootntr.png | BootNTR Selector |
| 5 | checkpoint.png | Checkpoint |
| 6 | cthulhu.png | Cthulhu |
| 7 | ctrmus.png | ctrmus, hShop (3hs) |
| 8 | daedalusx64.png | DaedalusX64-3DS |
| 9 | dsp1.png | DSP1 |
| 10 | fastplaycoin.png | FastPlayCoin |
| 11 | fbi.png | FBI, Homebrew Launcher, Universal-Updater, FBI Reloaded |
| 12 | fourthtube.png | FourthTube |
| 13 | ftpd.png | FTPD |
| 14 | gameyob.png | GameYob |
| 15 | godmode9.png | GodMode9, TinyFormat |
| 16 | gytb.png | GYTB |
| 17 | jksm.png | JKSM |
| 18 | level256.png | Level256 Installer |
| 19 | limeplayer.png | LimePlayer3DS |
| 20 | mgba.png | mGBA |
| 21 | nimbus.png | Pretendo (Nimbus) |
| 22 | notepad3ds.png | Notepad3DS |
| 23 | notifymii.png | NotifyMii |
| 24 | picodrive.png | PicoDrive for 3DS |
| 25 | pomegranate.png | Pomegranate |
| 26 | quickreboot.png | Quick Reboot |
| 27 | recovery.png | Recovery Tool 3DS |
| 28 | retroarch.png | RetroArch |
| 29 | satellazone.png | SatellaZone |
| 30 | snes9x.png | Snes9x for 3DS |
| 31 | tiksweep.png | tikSweep |
| 32 | twilightmenu.png | TWiLight Menu++ |
| 33 | updatesuppressor.png | Luma3DS Updater, UpdateSuppressor, 3DS Storefront, Thenaya |
| 34 | vice3ds.png | vice3DS |
| 35 | videoplayer.png | Video Player for 3DS |

Icons not relevant to an entry are simply reused as a fallback marker; entries
without a dedicated icon show the closest matching app's icon. If you'd like
a unique icon per app, add a 48x48 PNG to `icons/icons/`, list its name in
`ICONS` in the build script, and set that new index on the app entry.

---

## Regenerating the sheet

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
