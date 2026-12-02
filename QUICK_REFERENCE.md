# Quick Reference Guide

A quick reference for common UniStore tasks.

---

## Store URL Format

```text
https://raw.githubusercontent.com/USERNAME/REPO/main/unistore/FILENAME.unistore
```

This store's URL:

```text
https://raw.githubusercontent.com/pinkythegawd/pinky-unistore/main/unistore/pinky-store.unistore
```

---

## Minimum Required Fields

### storeInfo
```json
"storeInfo": {
    "title": "Store Name",
    "author": "Your Name",
    "description": "Description",
    "file": "store.unistore",
    "url": "https://...",
    "sheet": "store.t3x",
    "sheetURL": "https://...",
    "bg_index": 0,
    "bg_sheet": 0,
    "version": 3,
    "revision": 1
}
```

### App Info
```json
"info": {
    "title": "App Name",
    "author": "Developer",
    "description": "Description (<= 270 chars)",
    "version": "1.0.0",
    "category": ["utility"],
    "console": ["3DS"],
    "icon_index": 0,
    "sheet_index": 0
}
```

---

## Common Action Sequences

### Download & Install CIA
```json
"Download App.cia": {
    "script": [
        {"type": "downloadFile", "file": "URL", "output": "/App.cia", "message": "Downloading..."},
        {"type": "installCia", "file": "/App.cia", "message": "Installing..."},
        {"type": "deleteFile", "file": "/App.cia", "message": "Cleaning up..."}
    ]
}
```

### Download 3DSX
```json
"Download App.3dsx": {
    "script": [
        {"type": "downloadFile", "file": "URL", "output": "%3DSX%/App.3dsx", "message": "Downloading..."}
    ]
}
```

### Extract from an archive (zip / 7z)
```json
"Download App": {
    "script": [
        {"type": "downloadFile", "file": "URL.zip", "output": "/App.zip", "message": "Downloading..."},
        {"type": "extractFile", "file": "/App.zip", "input": "App.3dsx", "output": "%3DSX%/App.3dsx", "message": "Extracting..."},
        {"type": "extractFile", "file": "/App.zip", "input": "^folder", "output": "/folder", "message": "Extracting..."},
        {"type": "deleteFile", "file": "/App.zip", "message": "Cleaning up..."}
    ]
}
```

`input` is an exact inner path or a `^`-prefixed regex; an empty string
extracts the whole archive.

### Pull from a GitHub release without pinning a version
```json
{"type": "downloadRelease", "repo": "USER/REPO", "file": "asset-name.7z", "output": "/asset-name.7z"}
```

---

## Path Variables

| Variable | Path |
|----------|------|
| `%3DSX%` | `sdmc:/3ds/` |
| `%NDS%`  | `sdmc:/nds/` |
| `%CFG%`  | `sdmc:/3ds/Universal-Updater/` |

Root files are written with `output` starting at `/` (SD root), e.g.
`/luma/payloads/GodMode9.firm`.

---

## License Identifiers

| Identifier | License |
|------------|---------|
| `gpl-3.0` | GPL v3 |
| `gpl-2.0` | GPL v2 |
| `mit` | MIT |
| `zlib` | zlib |
| `mpl-2.0` | MPL 2.0 |
| `unlicense` | Unlicense |

---

## Date Format

```text
YYYY-MM-DD at HH:MM (UTC)
```

Example: `2024-03-10 at 14:30 (UTC)`

---

## Icon Index

| Value | Meaning |
|-------|---------|
| `0+` | Icon at that index in the store's `.t3x` sheet |
| `-1` | No icon (blank box) |

Icons are 48x48 PNGs packed in `icons/icons/` -> `icons/pinky-store.t3x` by
`tools/build_store.py`; the order in `ICONS` inside the build script defines
the index.

---

## Quick Commands

### Build the store
```bash
pip install pillow
python tools/build_store.py
```

### Validate structure
```bash
python tools/validate_store.py
```

### Check every download URL is live
```bash
python tools/check_urls.py 30
```

---

## Adding to Universal Updater

1. Settings → Select UniStore
2. Press **+**
3. Scan the QR (`pinky-store-qr.png`) or type the URL
4. Press Refresh later to pick up bumped revisions

---

**Created by pinkythegawd (MikePinku)**
