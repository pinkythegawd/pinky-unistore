# Contributing to Pinky's UniStore

Thank you for your interest in contributing! This guide will help you add new
applications to the store.

---

## The rules that keep this store working

1. **A download URL must be direct.** The 3DS HTTP stack handles short
   redirect chains (GitHub `releases/download/...` links are fine), but links
   to HTML pages or URLs requiring login/do not work.
2. **HTTPS only.**
3. **Verify before you commit.** Run `python tools/check_urls.py 30` — it
   HEAD-checks every URL in the store. CI runs the same check.
4. **Bump `REVISION`** in `tools/build_store.py` so users' consoles pick up
   the update.

---

## How to Add a New App (recommended: build script)

### Step 1: Gather information

- **App name / author / short description** (≤ 270 chars)
- **Direct download URL** from the app's GitHub Releases (both CIA and 3DSX
  when available)
- **Version, license, release date**
- **A 48x48 PNG icon** (transparent background)

### Step 2: Add the icon

Save the PNG as `icons/icons/<appkey>.png` (lowercase, no spaces), then add
`<appkey>` to the `ICONS` list in `tools/build_store.py`. The icon's index is
its position in that list; reference it with `ico="appkey"` when creating the
entry.

### Step 3: Add the entry

Add an `app(...)` block in `build_apps()` in `tools/build_store.py`:

```python
A.append(app("appkey", "Cool App", "Some Dev",
    "Short description of what the app does (max 270 chars).",
    "v1.0.0", "2026-01-01T00:00:00Z", "mit", "First release!",
    {
        "Download CoolApp.cia": cia_option(
            "https://github.com/USER/REPO/releases/download/v1.0.0/CoolApp.cia",
            "CoolApp.cia"),
        "Download CoolApp.3dsx": three_dsx_option(
            "https://github.com/USER/REPO/releases/download/v1.0.0/CoolApp.3dsx",
            "CoolApp.3dsx"),
    }))
```

Builders available in the script:

| Helper | Use for |
|--------|---------|
| `cia_option(url, name)` | Raw .cia: download → install → cleanup |
| `three_dsx_option(url, name)` | Raw .3dsx into `/3ds/` |
| `zip_extract_option(zip_url, zip_name, [(regex, out), ...])` | Pull files out of a zip/7z |
| `zip_cia_option(zip_url, zip_name, inner, name)` | Extract then install a CIA |

For anything else (multi-step installs, Luma title overlays like SatellaZone,
whole-SD bundles like FirmMux), pass the raw script list — see the existing
`app(...)` calls for examples. Supported action types: `downloadFile`,
`downloadRelease`, `installCia`, `extractFile`, `deleteFile`, `mkdir`, `copy`,
`move`, `rmdir`, `promptMessage`, `bootTitle`, `exit`.

### Step 4: Rebuild & verify

```bash
pip install pillow
python tools/build_store.py
python tools/validate_store.py
python tools/check_urls.py 30
```

### Step 5: Commit & push

The `revision` bump plus regenerated files trigger every user's console to
re-download the store.

```bash
git add -A
git commit -m "Add Cool App v1.0.0"
git push origin main
```

---

## How to Add a New App (JSON-only alternative)

If you prefer editing JSON by hand, add an object to `storeContent` in
`unistore/pinky-store.unistore`:

```json
{
    "info": {
        "title": "Cool App",
        "author": "Some Dev",
        "description": "Short description of what the app does.",
        "version": "v1.0.0",
        "category": ["utility"],
        "console": ["3DS"],
        "icon_index": -1,
        "sheet_index": 0,
        "last_updated": "2026-01-01 at 00:00 (UTC)",
        "license": "mit"
    },
    "Download CoolApp.cia": {
        "script": [
            {"type": "downloadFile", "file": "https://github.com/USER/REPO/releases/download/v1.0.0/CoolApp.cia",
             "output": "/CoolApp.cia", "message": "Downloading CoolApp.cia..."},
            {"type": "installCia", "file": "/CoolApp.cia", "message": "Installing CoolApp.cia..."},
            {"type": "deleteFile", "file": "/CoolApp.cia", "message": "Cleaning up..."}
        ]
    }
}
```

Note: `icon_index: -1` shows a blank icon. If you want a custom icon this way,
you must also rebuild the `.t3x` sheet (see step 2 above).

After editing by hand run:

```bash
python tools/validate_store.py
python tools/check_urls.py 30
```

…and don't forget to manually bump `revision` (in both the `.unistore` and the
`-info.json`).

---

## Choosing the right category

- `utility` — tools, managers, installers
- `emulator` — game emulators
- `game` — actual games
- `app` — end-user apps (browsers, players, readers)
- `media` — music/video apps
- `cfw` — custom firmware related tools (GodMode9, patches, Firm)
- `customization` — themes, badges, splash screens

---

## Un-archiving gotchas

`extractFile` takes either an exact inner path or a `^`-prefix regex:

- `"Alpha.3dsx"` — extracts the entry named exactly `Alpha.3dsx`
- `"^3ds"` — extracts everything under a top-level `3ds/` folder
- `""` — extracts the whole archive

Before writing a script, unzip the release on your PC and confirm the inner
file layout — this is the most common mistake when adding new apps.

---

## Reporting issues

- Dead links: open an issue with the app name and link
- Wrong icon: mention the app and what you expected

---

**Created by pinkythegawd (MikePinku)**
