<div align="center">
  <img src="assets/banner.svg" alt="Pinky's UniStore — free & legal homebrew for Nintendo 3DS, one tap install straight from Universal-Updater" width="100%">
</div>

# Pinky's Custom Universal Updater Store

![Version](https://img.shields.io/badge/version-2.1-important.svg)
![Apps](https://img.shields.io/badge/apps%20included-120-ff4f9a.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Platform](https://img.shields.io/badge/platform-3DS%2F2DS-red.svg)

A custom [Universal Updater](https://github.com/Universal-Team/Universal-Updater)
store with **120 carefully curated homebrew apps** for the Nintendo 3DS/2DS —
utilities, emulators, media players and CFW tools.

> **v2.0.0 (revision 2)** — This store was completely rebuilt. The previous
> revision shipped download links that pointed at releases which no longer
> (or never did) exist, so installs failed on console. Every download URL in
> the new store is a direct, verified link (tested by CI), and the store now
> ships a proper icon sheet.

---

## Add the store to Universal Updater

On your 3DS:

1. Open **Universal Updater**
2. Go to **Settings → Select UniStore**
3. Press **Add new (+)**
4. Pick **keyboard / URL entry** and type:

```text
https://raw.githubusercontent.com/pinkythegawd/pinky-unistore/main/unistore/pinky-store.unistore
```

Or scan the QR code below from the same screen:

![Pinky's Store QR Code](pinky-store-qr.png)

You can also drop [`unistore/pinky-store.unistore`](unistore/pinky-store.unistore)
into `sdmc:/3ds/Universal-Updater/stores/` on your SD card manually.

If the store doesn't show the newest apps after a while, open the store
selection screen and press **Refresh** — Universal-Updater re-downloads the
store when the `revision` number increases.

---

## Included applications (45)

### Utilities & System Tools

| App | Author | Version | Install options |
|-----|--------|---------|-----------------|
| FBI | Steveice10 (FBI-NH) | 2.6.1 | CIA, 3DSX |
| Checkpoint | Bernardo Giordano | v5.3.0 | CIA, 3DSX |
| Homebrew Launcher | fincs / devkitPro | v1.0 | CIA |
| JKSM | J-D-K | 05.08.2020 | CIA, 3DSX |
| 3DShell | joel16 | v5.1.0 | CIA, 3DSX |
| GodMode9 | d0k3 | v2.2.3 | FIRM → `/luma/payloads` |
| Universal-Updater | Universal-Team | v3.4.1 | CIA, 3DSX |
| FTPD | mtheall | v3.2.1 | CIA, 3DSX |
| 3DSident | joel16 | 0.94 | CIA, 3DSX |
| Notepad3DS | Maeve | 1.1.2 | CIA, 3DSX |
| Recovery Tool 3DS | joel16 | v1.40 | CIA, 3DSX |
| FastPlayCoin | CorySanin | v1.0 | CIA, 3DSX |
| BootNTR Selector | Nanquitas | v2.13.7 | 3DSX |
| tikSweep | DanTheMan827 | v1.1.2 | CIA, 3DSX |
| UpdateSuppressor | GiantBlargg | v0.2.0 | CIA, 3DSX |
| NotifyMii | Ryuzaki-MrL | 1.2 | CIA, 3DSX |
| Quick Reboot | Asellus | v1.0.1 | CIA, 3DSX |
| Luma3DS Updater | KunoichiZ | v2.6 | CIA, 3DSX |
| DSP1 | zoogie | v1.0 | CIA, 3DSX |
| 3DSController | CTurt | 0.6 | CIA, 3DSX |
| Cthulhu | Ryuzaki-MrL | 1.3.5 | 3DSX |
| 3DS Storefront | Drake-Rochelle | V0.6 | 3DSX |
| Thenaya | HackerRamb | v0.8.3 | CIA, 3DSX |
| FBI Reloaded | TheRealZora | 2.6.1 | CIA/3DSX, dark & light |
| TinyFormat | javimadgit | v1.0.0 | CIA, 3DSX |
| TIKdevil | Kyraminol | v0.2 | CIA, 3DSX |
| Pomegranate | sheepy0125 | v1.1.5 | CIA, 3DSX |
| hShop (3hs) | hShop Team | latest | CIA, 3DSX |

### Emulators

| App | Author | Version | Install options |
|-----|--------|---------|-----------------|
| mGBA | endrift | 0.10.5 | CIA, 3DSX |
| TWiLight Menu++ | DS-Homebrew | v27.25.1 | Full package |
| RetroArch | libretro | v1.21.0 | CIA, 3DSX |
| Snes9x for 3DS | bubble2k16 | v1.30 | CIA, 3DSX + SMDH + top screen |
| PicoDrive for 3DS | bubble2k16 | v0.94 | CIA, 3DSX + SMDH + top screen |
| DaedalusX64-3DS | MasterFeizz | v1.0 | CIA, 3DSX |
| GameYob | Drenn / SombrAbsol | 1.0.8 | CIA, 3DSX |
| vice3DS | badda71 | 2.4.2 | CIA, 3DSX |
| LimePlayer3DS | oreo639 | v0.0.10 | 3DSX |
| FourthTube | erievs | b34.1 | CIA, 3DSX |
| Video Player for 3DS | Core 2 Extreme | v1.8.0 | CIA, 3DSX, Old3DS high-RAM CIA |
| ctrmus | deltabeard | v0.5.3 | CIA, 3DSX |
| GYTB | MechanicalDragon0687 | 1.0 | CIA, 3DSX |
| Anemone3DS | astronautlevel2 | v3.0.1 | CIA, 3DSX |
| BootNTR Selector | Nanquitas | v2.13.7 | 3DSX |
| Level256 Installer | Tekito-256 | v2.0.0 | CIA |
| SatellaZone | MegaPika | 2.2.1 | Luma title patch (USA/EUR) |
| Pretendo (Nimbus) | Pretendo Network | v2.2.0 | CIA, 3DSX |
| FirmMux | nextcode4u | v1.0.4-beta8 | SD-root bundle |

*(Some apps appear under more than one grouping above; the store itself lists
them once each, 120 apps total.)*

### What each format means

- **CIA** — installed to the HOME menu (requires CFW)
- **3DSX** — copied to `/3ds/` for the Homebrew Launcher
- **FIRM** — firmware payload, copied into `/luma/payloads/` for Luma's
  chainloader
- **Luma title patch** — ROM-hack style overlay written into `/luma/titles/`

---

## Store URLs

| File | URL |
|------|-----|
| Store (`revision 2`) | `https://raw.githubusercontent.com/pinkythegawd/pinky-unistore/main/unistore/pinky-store.unistore` |
| Icon sheet | `https://raw.githubusercontent.com/pinkythegawd/pinky-unistore/main/icons/pinky-store.t3x` |
| Info JSON | `https://raw.githubusercontent.com/pinkythegawd/pinky-unistore/main/unistore/pinky-store-info.json` |

---

## Repository layout

```
pinky-unistore/
├── .github/
│   └── workflows/
│       └── validate.yml          # CI: JSON validation + live URL check
├── unistore/
│   ├── pinky-store.unistore      # the store file (what the 3DS downloads)
│   └── pinky-store-info.json     # store metadata (fast updates)
├── icons/
│   ├── pinky-store.t3x           # icon sprite sheet (35 icons, 48x48)
│   └── icons/                    # source PNGs used to build the sheet
├── tools/
│   ├── build_store.py            # regenerates the .unistore + .t3x
│   ├── validate_store.py         # JSON/structure validation
│   ├── check_urls.py             # verifies every download URL is live
│   └── download_urls.txt         # URL list produced by the build
├── assets/
│   └── images/
│       └── screenshots/          # screenshots for the app pages
├── pinky-store-qr.png            # QR code for the store URL
└── README.md
```

---

## Maintaining the store

### Rebuilding after you change anything

```bash
pip install pillow
python tools/build_store.py
```

This regenerates:

- `unistore/pinky-store.unistore`
- `unistore/pinky-store-info.json`
- `icons/pinky-store.t3x` (built from `icons/icons/*.png`, 48x48)
- `tools/download_urls.txt`

Bump `REVISION` in `tools/build_store.py` whenever the store content changes;
Universal-Updater re-downloads stores only when the revision increases.

### Validating & checking links

```bash
python tools/validate_store.py   # structure checks
python tools/check_urls.py 30    # HEAD-check every download URL
```

Both are wired into [GitHub Actions](.github/workflows/validate.yml) so a PR
with a dead link can't sneak in silently (URL check is `continue-on-error`
in CI so a temporary CDN hiccup doesn't block merges).

### Adding a new app

Either:

- **Recommended:** add an entry to `build_apps()` in
  [`tools/build_store.py`](tools/build_store.py), drop a 48x48 `name.png`
  into `icons/icons/`, add its name to `ICONS`, bump `REVISION`, and run the
  build script; or
- Edit `unistore/pinky-store.unistore` directly — a JSON array of entries
  under `storeContent`. Each entry has an `info` object and download options
  whose values are lists ("script") of actions
  (`downloadFile`, `installCia`, `extractFile`, `deleteFile`, `mkdir`,
  `copy`, `move`, `rmdir`, `promptMessage`, `bootTitle`, `exit`). See
  [CONTRIBUTING.md](CONTRIBUTING.md) for a full walkthrough with examples.

**Golden rules for working downloads:**

1. URLs must be **direct** — the 3DS resolves limited redirect chains. GitHub
   release asset URLs (`github.com/<user>/<repo>/releases/download/...`)
   work; generic links to HTML pages do not.
2. HTTPS only.
3. Test the URL before committing: `python tools/check_urls.py`.
4. Zips can be handled with `downloadFile` + `extractFile` — but confirm the
   inner file paths first (unzip the archive on your PC).

---

## Troubleshooting

### Store doesn't appear
- Check the URL was typed exactly (no trailing comma / space).
- It must be the raw `*.unistore` file — view on GitHub must show JSON.
- Regenerate / refresh the store from the store selection screen.

### A specific download fails
- Old revisions of this store (before `revision 2`) shipped links to GitHub
  repos that have been deleted or moved. **Re-add the store / force a
  refresh** so Universal-Updater downloads the fixed revision 2 store.
- Check your 3DS has an active Wi-Fi connection and free SD space.
- Try again later — GitHub occasionally rate-limits downloads.

### A CIA won't install
- Requires custom firmware (Luma3DS) and FBI installed (also available in
  this store).
- Some apps (e.g. GodMode9, SatellaZone, FirmMux) do not install as plain
  CIAs; they extract files into specific folders, described in the entry's
  release notes.

### Icons look wrong / blank
- Make sure the icon sheet downloaded successfully (it should be ~1 MB on
  your SD card in `/3ds/Universal-Updater/stores/`).
- Delete the cached `pinky-store.t3x` from the SD card and refresh the store.

---

## Changelog

| Version / revision | Notes |
|--------------------|-------|
| 2.1 / revision 6 | Added 74 more GitHub-sourced apps (RetroBrew, Whats3DS, TriCord, Telegram/AAhead, LocalSend 3DS, Plex3DS, scratch 3DS, AO3 reader, emulators & media apps and more; see APPS_LIST.md) with their own unique icons |
| 2.0.0 / revision 2 | Full rebuild: every download URL verified live, icon sheet (T3X) actually ships, CFW tools & emulators refreshed to latest releases, broken/abandoned apps (NXShell, Themely, NinjaCam, BlargSNES, 3DNES, CHIP-3DS, PHBank, dead hShop 3hs repo, dead CTRMusic / pinkythegawd tool repos, etc.) removed. |
| 1.0.0 / revision 1 | Initial auto-generated catalog with 59 app entries. Known problem: most download URLs were not verified and returned 404. |

---

## Credits / Data sources

- Store format documentation and inspiration: [Universal-Team](https://universal-team.net/)
  ([Universal-DB](https://db.universal-team.net/),
  [Universal-Updater Wiki](https://github.com/Universal-Team/Universal-Updater/wiki))
- Download URL metadata sourced from Universal-DB (used under the terms of
  that repository — "Data from Universal-DB" credit) plus direct releases of
  each upstream project.
- All homebrew apps remain the property of their respective authors.

---

## License

MIT — see [LICENSE](LICENSE). Individual homebrew apps retain their original
licenses.

**Created and maintained by pinkythegawd (MikePinku)** —
[@pinkythegawd](https://github.com/pinkythegawd) 🎮
