# Project Summary: Pinky's Custom Universal Updater Store

---

## Overview

This project provides a complete, ready-to-use custom UniStore for Nintendo
3DS/2DS Universal Updater, created by **pinkythegawd (MikePinku)**.

**Current state (v2.4, revision 12):** the store was fully rebuilt after
revision 1's download links turned out to be dead. All 124 entries now point
at verified, live download URLs (checked locally and by CI; 213 URLs, 100%
passing), and the store ships a real 124-icon `.t3x` sprite sheet with a
unique official icon per app.

---

## What's Included

### Core Files
| File | Description |
|------|-------------|
| `unistore/pinky-store.unistore` | Main store file — 124 verified apps |
| `unistore/pinky-store-info.json` | Store metadata (matches storeInfo) |
| `icons/pinky-store.t3x` | Icon sprite sheet (124 icons, tex3ds-compatible) |
| `icons/icons/*.png` | Source 48x48 icons for the sheet |
| `pinky-store-qr.png` | QR code for the store URL |

### Tooling & CI
| File | Purpose |
|------|---------|
| `tools/build_store.py` | Regenerates the `.unistore`, info JSON and `.t3x` |
| `tools/validate_store.py` | Structural validation of the store JSON |
| `tools/check_urls.py` | Verifies every download URL is live |
| `tools/download_urls.txt` | URL list produced by the build |
| `.github/workflows/validate.yml` | CI: JSON validation + link check |

### Documentation
| File | Purpose |
|------|---------|
| `README.md` | Main documentation |
| `APPS_LIST.md` | Complete app catalog with versions & options |
| `SETUP.md` | Step-by-step setup guide |
| `CONTRIBUTING.md` | How to add apps |
| `QUICK_REFERENCE.md` | Quick command / format reference |

### Other
| File | Purpose |
|------|---------|
| `LICENSE` | MIT License |
| `.gitignore` | Git ignore rules |

---

## Store Information

```json
{
  "title": "Pinky's Custom Store",
  "author": "pinkythegawd (MikePinku)",
  "description": "A curated Universal Updater store with working homebrew downloads for Nintendo 3DS/2DS: utilities, emulators, media and CFW tools.",
  "version": 3,
  "revision": 12,
  "total_apps": 124
}
```

---

## Store URL

```text
https://raw.githubusercontent.com/pinkythegawd/pinky-unistore/main/unistore/pinky-store.unistore
```

## QR Code

![Pinky's Store QR Code](pinky-store-qr.png)

---

## Quick Start

### On the 3DS

1. Open **Universal Updater**
2. Go to **Settings → Select UniStore**
3. Press **+** → enter the URL above (or scan the QR)
4. Refresh the store when its `revision` bumps

### Maintaining the store

```bash
pip install pillow
python tools/build_store.py      # rebuild store + icons
python tools/validate_store.py   # structure check
python tools/check_urls.py 30    # link check
git commit -am "Update store"
```

---

## Included Applications (124)

### Category Breakdown

| Category | Count |
|----------|-------|
| utility | 28 entries |
| emulator | 8 apps |
| app / media | 10 entries |
| cfw | 5 entries |
| customization | 1 app |

Full table with versions and install options: [APPS_LIST.md](APPS_LIST.md).

---

## Project Structure

```
pinky-unistore/
├── .github/workflows/validate.yml
├── unistore/
│   ├── pinky-store.unistore
│   └── pinky-store-info.json
├── icons/
│   ├── pinky-store.t3x
│   ├── icons/*.png
│   └── README.md
├── tools/
│   ├── build_store.py
│   ├── validate_store.py
│   ├── check_urls.py
│   └── download_urls.txt
├── assets/images/screenshots/
├── README.md
├── APPS_LIST.md
├── SETUP.md
├── CONTRIBUTING.md
├── QUICK_REFERENCE.md
├── PROJECT_SUMMARY.md
├── pinky-store-qr.png
└── LICENSE
```

---

## Key Features

- ✅ **120 verified apps** — every download URL tested live
- ✅ **Real icon sheet** — a proper 120-icon `.t3x` is shipped
- ✅ **Build tooling** — one command regenerates the whole store
- ✅ **CI validation** — JSON checks + link checks on every push
- ✅ **Categorized** — utility / emulator / media / cfw
- ✅ **Expandable** — documented entry format + build script
- ✅ **Version controlled** — revision tracking for auto-updates

---

## Creator Credits

**Created by: pinkythegawd (MikePinku)**

GitHub: [@pinkythegawd](https://github.com/pinkythegawd)

This credit must remain in:
- The `.unistore` file (`storeInfo.author`)
- README.md
- All project documentation

---

## License

MIT License — see LICENSE file.

Note: Individual homebrew apps retain their original licenses.

---

## Version History

| Version | Revision | Changes |
|---------|----------|---------|
| 2.4 | 12 | BrewShop, CozyDock & LayerForge removed from the store (their builds corrupt the HOME Menu on hardware; return once rebuilt) |
| 2.3.2 | 11 | 🌸 BrewShop CIA rebuilt and restored (CIA & 3DSX both available again) |
| 2.3.1 | 10 | 🌸 BrewShop, CozyDock & LayerForge switched to 3DSX-only installs (their original CIA builds crashed the HOME Menu on some consoles) |
| 2.3 | 9 | +7 apps: freeShop, Ghost eShop, redShop NDS, Themezer, BrewShop, CozyDock, LayerForge (127 total) |
| 2.2 | 8 | Glitched Plex3DS icon fixed (official Plex banner art); AO3 & ReSharp3DS icons refreshed |
| 2.1.1 | 7 | README redesign + generated app tables; mirror repo synced |
| 2.1 | 6 | +74 GitHub-sourced apps (120 total); unique icon per app; 1024px atlas |
| 2.0.4 | 5 | hShop & Homebrew Launcher icon fixes |
| 2.0.3 | 4 | Unique icon per app (46/46) |
| 2.0.2 | 3 | Icon sheet sprite order fixed (scrambled icons on hardware) |
| 2.0.0 | 2 | Full rebuild: all links verified, icon sheet added, outdated/dead apps removed, build tooling + CI added |
| 1.0.0 | 1 | Initial catalog with 59 app entries (most download URLs were unverified and dead) |

---

**Happy Homebrewing! 🎮**

*Created with love by pinkythegawd (MikePinku)*
