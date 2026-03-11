# Quick Reference Guide

A quick reference for common UniStore tasks.

---

## Store URL Format

```
https://raw.githubusercontent.com/USERNAME/REPO/main/unistore/FILENAME.unistore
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
    "version": 3,
    "revision": 1
}
```

### App Info
```json
"info": {
    "title": "App Name",
    "author": "Developer",
    "description": "Description",
    "version": "1.0.0",
    "category": ["utility"],
    "console": ["3DS"]
}
```

---

## Common Action Sequences

### Download & Install CIA
```json
"Download App.cia": [
    {
        "type": "downloadFile",
        "file": "URL",
        "output": "sdmc:/App.cia"
    },
    {
        "type": "installCia",
        "file": "/App.cia"
    },
    {
        "type": "deleteFile",
        "file": "sdmc:/App.cia"
    }
]
```

### Download 3DSX
```json
"Download App.3dsx": [
    {
        "type": "downloadFile",
        "file": "URL",
        "output": "%3DSX%/App.3dsx"
    }
]
```

### Extract FIRM Payload
```json
"Download Payload": [
    {
        "type": "downloadFile",
        "file": "URL.zip",
        "output": "sdmc:/payload.zip"
    },
    {
        "type": "extractFile",
        "file": "sdmc:/payload.zip",
        "input": "payload.firm",
        "output": "sdmc:/luma/payloads/payload.firm"
    },
    {
        "type": "deleteFile",
        "file": "sdmc:/payload.zip"
    }
]
```

---

## Categories

| Category | Use For |
|----------|---------|
| `utility` | Tools, managers |
| `emulator` | Game emulators |
| `game` | Games |
| `cfw` | Custom firmware |
| `customization` | Themes, badges |
| `media` | Players |
| `tools` | Dev tools |

---

## Path Variables

| Variable | Path |
|----------|------|
| `%3DSX%` | `sdmc:/3ds/` |
| `%NDS%` | `sdmc:/nds/` |
| `%GBA%` | `sdmc:/gba/` |
| `%CFG%` | `sdmc:/3ds/Universal-Updater/` |

---

## License Identifiers

| Identifier | License |
|------------|---------|
| `gpl-3.0` | GPL v3 |
| `gpl-2.0` | GPL v2 |
| `mit` | MIT |
| `bsd` | BSD |
| `apache-2.0` | Apache 2.0 |
| `mpl-2.0` | MPL 2.0 |
| `unlicense` | Unlicense |

---

## Date Format

```
YYYY-MM-DD at HH:MM (UTC)
```

Example: `2024-03-10 at 14:30 (UTC)`

---

## Version Format

```
v1.0.0
1.0.0
r123
```

---

## Icon Index

| Value | Meaning |
|-------|---------|
| `0+` | Icon at that index |
| `-1` | No icon |

---

## Quick Commands

### Validate JSON
```bash
jsonlint store.unistore
```

### Test URL
```bash
curl -I "https://your-url"
```

---

## File Structure

```
repo/
├── unistore/
│   └── store.unistore
├── icons/
│   └── store.t3x
├── README.md
└── LICENSE
```

---

## Adding to Universal Updater

1. Settings → Select UniStore
2. Press **+**
3. Enter URL
4. Done!

---

**Created by pinkythegawd (MikePinku)**
