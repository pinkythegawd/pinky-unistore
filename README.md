<div align="center">
  <img src="assets/banner.svg" alt="Pinky's UniStore — free & legal homebrew for Nintendo 3DS, one tap install straight from Universal-Updater" width="100%">
  <br><br>
  <!-- badges -->
  <a href="#-included-applications"><img src="https://img.shields.io/badge/apps%20included-124-ff4f9a?style=for-the-badge&labelColor=1b1628" alt="120 apps"></a>
  <img src="https://img.shields.io/badge/links%20verified-217%20%2F%20217-b76bff?style=for-the-badge&labelColor=1b1628" alt="206 verified URLs">
  <a href="#-quick-install"><img src="https://img.shields.io/badge/install%20time-%3C%2060%20sec-7ee2ff?style=for-the-badge&labelColor=1b1628" alt="install under a minute"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-77e2b8?style=for-the-badge&labelColor=1b1628" alt="MIT license"></a>
  <img src="https://img.shields.io/badge/platform-3DS%20%2F%202DS-ffd166?style=for-the-badge&labelColor=1b1628" alt="3DS / 2DS">
  <br>
  <p>
    <b>A hand-curated Universal-Updater store</b> for the Nintendo 3DS &amp; 2DS.<br>
    Utilities, emulators, music/video players, messengers, games &amp; CFW tools —
    <b>every single download link verified live</b>, with a proper icon for every app.
  </p>
  <a href="#-quick-install">📥 Install the store</a> ·
  <a href="#-included-applications">🛍 Browse the catalog</a> ·
  <a href="#-maintaining-the-store">🛠 Build &amp; contribute</a> ·
  <a href="#-troubleshooting">🔥 Fix problems</a>
</div>

<br>

> [!IMPORTANT]
> **Revision 9 (v2.3)** — this store was rebuilt from zero after the old revision
> shipped links to releases that never existed. Today every URL is a
> direct, HEAD-checked release download and every app has its own icon.
> If you added the store before: open <kbd>Settings → Select UniStore</kbd> and
> press <kbd>Refresh</kbd>, or simply re-add it using the steps below.

## ✨ Why this store

- ✅ **120 working apps** — every download URL is a *direct* release asset, tested live by CI (`tools/check_urls.py`)
- 🎨 **One unique icon per app** — a 512px→1024px T3X sprite sheet built from each project's real art (no blank boxes, no duplicates)
- ⚡ **Fast updates** — store metadata is a separate lightweight JSON, so app lists refresh quickly on console
- 🧩 **Sanity-checked scripts** — install actions only use battle-tested UniStore actions (`downloadFile`, `installCia`, `extractFile`, …)
- 🔄 **Automated** — GitHub Actions re-validates the store JSON and re-checks all 206 download URLs on every commit
- 💗 **Curated** — from core classics (FBI, GodMode9, TWiLight Menu++) to new community gems, organized in 9 categories

## 📥 Quick install

**On the console** (needs Wi-Fi; custom firmware recommended):

1. Open **Universal-Updater** on your 3DS
2. Press <kbd>❮ START</kbd> → **Settings → Select UniStore**
3. Press <kbd>+ Add new</kbd> and enter:

   ```text
   https://raw.githubusercontent.com/pinkythegawd/pinky-unistore/main/unistore/pinky-store.unistore
   ```

4. Select the store and press **Refresh** — done, browse away ✨

Or scan the QR code from the same screen:

<div align="center">
  <img src="pinky-store-qr.png" alt="QR code — scan it in Universal-Updater to add this store" width="220">
</div>

<details>
<summary><b>Manual install via SD card</b></summary>

```text
1. Download  unistore/pinky-store.unistore  from this repo
2. Copy it into  sdmc:/3ds/Universal-Updater/stores/
3. Launch Universal-Updater, pick the store, press Refresh
```

The icon sheet (`pinky-store.t3x`, ~4 MB) is fetched automatically from this
repository — nothing else to copy.
</details>

---

## 🛍 Included applications

**124 apps** organized in 9 categories — a curated core plus **78 community
discoveries** added straight from each project's latest GitHub release.
The full table with every source repository lives in
[**APPS_LIST.md**](APPS_LIST.md).

<details>
<summary><b>🧰 Utilities &amp; System Tools</b> &nbsp;·&nbsp; file managers, FTP, save tools, e-shops, system info …</summary>

| App | Author | Version | Install |
|-----|--------|---------|---------|
| 3DS Drop | lafiabrew | v1.0.0 | CIA, 3DSX |
| 3DS Recorder | BolgarMaxym97 | v2.0.3 | CIA, 3DSX |
| 3DS Storefront | Drake-Rochelle | V0.6 | 3DSX |
| 3DSController | CTurt | 0.6 | CIA, ZIP extract |
| 3dsDirStat | Phibonacci | v1.0 | CIA, 3DSX |
| 3dsDL | ankushKun | v0.10.0 | CIA, 3DSX |
| 3DShell | joel16 | v5.1.0 | CIA, 3DSX |
| 3DSident | joel16 | 0.94 | CIA, 3DSX |
| Bandolero 3DS | Tristanabs | 2.3.1_NX2 | CIA, 3DSX |
| BootNTR Selector | Nanquitas | v2.13.7 | 3DSX |
| BootNTR Selector (ntr-hr) | xzn / PabloMK7 | v0.3.9.0 | CIA |
| Cement | Synaelle | v1.7.1 | CIA, 3DSX |
| Checkpoint | Bernardo Giordano | v5.3.0 | CIA, 3DSX |
| Comet | verypedro | v3.4 | CIA, 3DSX |
| Cthulhu | Ryuzaki-MrL | 1.3.5 | 3DSX |
| DSP1 | zoogie | v1.0 | CIA, 3DSX |
| FastPlayCoin | CorySanin / MrCheeze | v1.0 | CIA, 3DSX |
| FBI | Steveice10 | 2.6.1 | CIA, 3DSX |
| FBI Reloaded | TheRealZora | 2.6.1 | CIA, 3DSX |
| FBI Reloaded (FR) | cooolgamer | 1.1.0 | CIA, 3DSX |
| Fire TV Remote | kaiwalyaharkare | v1.0.1 | CIA, 3DSX |
| freeShop (upstream) | Ghost0159 / Steveice10 | latest | CIA, 3DSX |
| Ghost eShop | RayKux / Ghost eShop Team | latest | CIA, 3DSX |
| FirmMux | nextcode4u | v1.0.4-beta8 | ZIP extract |
| FTB | fosterbarnes | v0.0.56 | CIA, 3DSX |
| FTPD | mtheall | v3.2.1 | CIA, 3DSX |
| GameVault Exporter | domhit | v0.1.1 | CIA, ZIP extract |
| Glyph3D | Guzzler829 | v1.0.0 | CIA, 3DSX |
| GodMode9 | d0k3 | v2.2.3 | FIRM → `/luma/payloads` |
| Homebrew Launcher | fincs / devkitPro | v1.0 | CIA |
| Homebrew Menu (official) | devkitPro | v2.4.4 | ZIP extract |
| hShop (3hs) | hShop Team | latest | CIA, 3DSX |
| Level256 Installer | Tekito-256 | v2.0.0 | CIA |
| LocalSend 3DS | thevalmarch | v1.1.0 | CIA, 3DSX |
| Luma3DS Updater | KunoichiZ | v2.6 | CIA, 3DSX |
| NightClock | Michele-3ds | v1.04 | CIA, 3DSX |
| Notepad3DS | Maeve | 1.1.2 | CIA, 3DSX |
| NotifyMii | Ryuzaki-MrL | 1.2 | CIA, 3DSX |
| NSA | tinaut1986 | v1.1.6 | CIA, 3DSX |
| PadTest | lafiabrew | v1.0.0 | CIA, 3DSX |
| PictoRelay | ShinMikite | v1.5.12 | CIA |
| Plustendo | Plustendo | 1.0.1 | CIA, 3DSX |
| Pomegranate | sheepy0125 | v1.1.5 | CIA, 3DSX |
| Quick Reboot | Asellus | v1.0.1 | CIA, 3DSX |
| Recovery Tool 3DS | joel16 | v1.40 | CIA, 3DSX |
| redShop NDS | boop453 | latest (main) | CIA |
| ReSharp3DS | saiitanaa | v2.3.6 | CIA, 3DSX |
| Roku Remote 3DS | nohsaidnottoplay-blip | v1.4.0 | CIA, 3DSX |
| SpeedyFTP | Octoblimp | v1.0.5 | CIA, 3DSX |
| SysMon | Just-a-Spider | v0.3.5 | CIA, 3DSX |
| Thenaya | HackerRamb | v0.8.3 | CIA, 3DSX |
| TIKdevil | Kyraminol | v0.2 | CIA, 3DSX |
| tikSweep | DanTheMan827 | v1.1.2 | CIA, 3DSX |
| TinyFormat | javimadgit | v1.0.0 | CIA, 3DSX |
| Tomodachi Life Save Editor | kiyoshithekidd | v1.0.4 | CIA, 3DSX |
| Tor3DS | DisLoPik | v1.0 | CIA, ZIP extract |
| UC2 Calibrations | cylin577 | v2.0.0 | CIA, 3DSX |
| Universal-Updater | Universal-Team | v3.4.1 | CIA, 3DSX |
| UpdateSuppressor | GiantBlargg | v0.2.0 | CIA, 3DSX |
</details>

<details>
<summary><b>🎮 Emulators &amp; Retro Gaming</b> &nbsp;·&nbsp; GBA, DS, SNES, N64, C64 …</summary>

| App | Author | Version | Install |
|-----|--------|---------|---------|
| ctr64 | gl91306 | v0.9.5 | CIA |
| DaedalusX64-3DS | MasterFeizz | v1.0 | CIA, 3DSX |
| GameYob | Drenn / SombrAbsol | 1.0.8 | CIA, 3DSX |
| LimePlayer3DS | oreo639 | v0.0.10 | 3DSX |
| mGBA | endrift | 0.10.5 | CIA, 3DSX |
| PicoDrive for 3DS | bubble2k16 | v0.94 | CIA, 3DSX |
| RetroArch | libretro | v1.21.0 | CIA, 3DSX |
| Snes9x for 3DS | bubble2k16 | v1.30 | CIA, 3DSX |
| TWiLight Menu++ | DS-Homebrew | v27.25.1 | Full package |
| vice3DS | badda71 | 2.4.2 | CIA, 3DSX |

</details>

<details>
<summary><b>💾 Save Managers &amp; Sync</b> &nbsp;·&nbsp; cloud &amp; cross-device saves …</summary>

| App | Author | Version | Install |
|-----|--------|---------|---------|
| 3DS SaveSync | programgames | v3.15.0 | CIA, 3DSX |
| CloudPoint | dwalker109 | 0.9.2 | CIA, 3DSX |
| DaeMoon | mirusu400 | v0.1.2 | CIA |
| JKSM | J-D-K | 05.08.2020 | CIA, 3DSX |
| RomM Save Sync | owenlejeune | v0.3.0 | CIA, 3DSX |

</details>

<details>
<summary><b>🎬 Media Players &amp; Streaming</b> &nbsp;·&nbsp; YouTube, Plex, Spotify, trackers …</summary>

| App | Author | Version | Install |
|-----|--------|---------|---------|
| ClouDS Music | cadl | v1.3.0 | CIA, 3DSX |
| Canary Music | narayanx | v1.3.0 | CIA, 3DSX |
| CyberPlayer 3DS | Taifuoguru | 1.0.7 | CIA, 3DSX |
| ctrmus | deltabeard | v0.5.3 | CIA, 3DSX |
| Descry | patausx | v1.0.7 | CIA, 3DSX |
| DualPlex | thoughts3rased | V1.1 | CIA, 3DSX |
| FourthTube | erievs / Core 2 Extreme | b34.1 | CIA, 3DSX |
| GYTB | MrCheeze / MechanicalDragon0687 | 1.0 | CIA, ZIP extract |
| MIVF Player | Oldhimaster1 | 0.1.1_preview | CIA |
| PandaFlow | PandaAkiraNakai | v1.1.0 | 3DSX |
| Plex3DS | herdlevar | v0.2.16 | CIA, 3DSX |
| SpotiBacan | ohquebacan | v1.2 | CIA |
| Spotify3DS | avncharlie | 1.5.3 | CIA, 3DSX |
| StreaMu | imissuuuu | v1.5.1 | CIA, 3DSX |
| SZMY Music Player | czyrustuazon | 1.1.2 | CIA, 3DSX |
| Topos Video Player | mockmodular | 1.12.3.4 | CIA |
| Video Player for 3DS | Core 2 Extreme | v1.8.0 | CIA, 3DSX |
| 3DSoundShell | Adritain09 → Adritrain09 | V0.99 | CIA, 3DSX |
| 3DSTP Tracker Player | maximalmax90 | v1.0.3 | 3DSX |

</details>

<details>
<summary><b>💬 Messaging &amp; Social</b> &nbsp;·&nbsp; WhatsApp, Telegram, Discord, Bluesky …</summary>

| App | Author | Version | Install |
|-----|--------|---------|---------|
| AAhead (Telegram) | Memetrix | v0.1.0 | CIA |
| AuroraChat | Unitendo | v7.1 | CIA, 3DSX |
| ChatNow | jamesrhg | v1.0.3 | CIA |
| DingPlay Chat | Sonalpt | v0.1.2 | CIA, 3DSX |
| FriendMii | joel16 | v1.00 | CIA, 3DSX |
| Indigo | ewanc26 | v0.21.0 | 3DSX |
| Line for 3DS | Core 2 Extreme | v2.0.0.1 | CIA, 3DSX |
| NoteRoom | SprtnDio | v4.6 | CIA, 3DSX |
| TriCord | 2b-zipper | v0.6.1 | CIA |
| Whats3DS | KaykCaputo | v0.1.7 | CIA, 3DSX |

</details>

<details>
<summary><b>🌐 Web &amp; Reading</b> &nbsp;·&nbsp; browsers, AO3, Google Maps …</summary>

| App | Author | Version | Install |
|-----|--------|---------|---------|
| 3DS Google Maps | Oldhimaster1 | v2.3.1 | CIA, 3DSX |
| AO3 on 3DS | bird-eater | V1.0.2 | 3DSX |
| Booru3DS | Misakii-P | v1.3 | CIA, 3DSX |
| Lynx for 3DS | PeterWarrington | 2.0.1 | CIA, 3DSX |

</details>

<details>
<summary><b>🕹 Games &amp; Playable</b> &nbsp;·&nbsp; downloads &amp; takeovers …</summary>

| App | Author | Version | Install |
|-----|--------|---------|---------|
| CTGP-7 Launcher | PabloMK7 | v1.1 | CIA |
| CTGP-7 Mod Manager | Team BrewSearch | v1.0.0 | CIA, 3DSX |
| Magic Draw | natsuneco | v2.2.0 | CIA, 3DSX |
| PocketPKMN | Medarotter26 | v0.97 | CIA, 3DSX |
| RetroBrew | yousefnajjar101 | v2.1.1 | CIA, 3DSX |
| Scratch Everywhere | ScratchEverywhere | 1.3 | CIA, 3DSX |

</details>

<details>
<summary><b>🎨 Creative &amp; Customization</b> &nbsp;·&nbsp; themes, cameras, drawing …</summary>

| App | Author | Version | Install |
|-----|--------|---------|---------|
| Anemone3DS | astronautlevel2 | v3.0.1 | CIA, 3DSX |
| Themezer | ThemezerNX | v1.4.0 | CIA, 3DSX |
| CyberCamera | Taifuoguru | 1.1 | CIA, 3DSX |
| PixelPix3D | z-alzayer | v1.17 | CIA, 3DSX |
| Pocket Compiler | PlanetDogeCodes | v1.0.0 | 3DSX |

</details>

<details>
<summary><b>⚙️ CFW, Firmware &amp; Plugins</b> &nbsp;·&nbsp; payloads, installers, patches …</summary>

| App | Author | Version | Install |
|-----|--------|---------|---------|
| 3DSRPC Luma Plugin | SirWaffly | v1.0.0 | Extract → `/luma/plugins` |
| AuroraOS Installer | Team AuroraOS | v1.2 | CIA, 3DSX |
| GodMode9 Cart Fixer | skawo | 2.00 | Extract → `/luma/payloads` + `/gm9/luascripts` |
| Omni10 | Omni-3DS | v1.1.2 | Extract → `/luma/payloads` + `/3ds/Omni10` |
| Pretendo (Nimbus) | Pretendo Network | v2.2.0 | CIA, ZIP extract |
| SatellaZone | MegaPika | 2.2.1 | Luma title patch |

</details>

> <b>120 apps total</b> — the store lists each one exactly once.

### 🔖 Install format legend

| Symbol | Meaning |
|--------|---------|
| **CIA** | Installed straight to the HOME menu (requires CFW) |
| **3DSX** | Copied to `/3ds/` — runs from the Homebrew Launcher |
| **FIRM** | Firmware payload placed into `/luma/payloads/` for Luma's chainloader |
| **Luma title patch** | ROM-hack style overlay written into `/luma/titles/` |
| **ZIP extract** | Extracted from a downloaded archive; paths are shown in Universal-Updater |

---

## 🛠 Maintaining the store

<details>
<summary><b>🔄 Rebuilding after changes</b></summary>

```bash
pip install pillow
python tools/build_store.py
```

Regenerates `unistore/pinky-store.unistore`, `unistore/pinky-store-info.json`,
`icons/pinky-store.t3x` and `tools/download_urls.txt`.

> <b>Golden rule:</b> bump <code>REVISION</code> in
> <code>tools/build_store.py</code> whenever the store content changes —
> Universal-Updater only re-downloads a store whose <i>revision</i> increased.

</details>

<details>
<summary><b>✅ Validation &amp; link checking</b></summary>

```bash
python tools/validate_store.py    # structure & format checks
python tools/check_urls.py 30     # HEAD-check every download URL (219 today)
```

Both run in [GitHub Actions](.github/workflows/validate.yml) on every push, so
a PR with a dead link or broken JSON can't slip through silently.

</details>

<details>
<summary><b>➕ Adding a new app</b></summary>

1. Drop a **48×48** `name.png` into `icons/icons/`
2. Add the name to the `ICONS` list in `tools/build_store.py`
3. Add an `app(...)` block in `build_apps()` — or a JSON entry in
   `tools/github_apps.json` (the data-driven GitHub-sources list) — with
   **direct** download URLs from the project's releases
4. Bump `REVISION`, then run the build + both validation scripts
5. Publish — [CONTRIBUTING.md](CONTRIBUTING.md) has a full walkthrough incl.
   zip-extract recipes

**Rules for links that survive on console:**

- 🎯 **Direct asset URLs only** — GitHub release links
  (`github.com/<user>/<repo>/releases/download/...`) work; HTML pages, and
  multi-hop redirects, do not
- 🔒 HTTPS only
- 🧪 Run `python tools/check_urls.py` before committing — never trust a URL
  you haven't tested
- 📦 For zips, confirm the inner paths on your PC first

</details>

<details>
<summary><b>📁 Repository layout</b></summary>

```text
pinky-unistore/
├── .github/workflows/validate.yml   # CI: JSON validation + live URL check
├── unistore/
│   ├── pinky-store.unistore         # the store file (what the 3DS downloads)
│   └── pinky-store-info.json        # store metadata (fast updates)
├── icons/
│   ├── pinky-store.t3x              # icon sprite sheet (120 icons, 48x48)
│   └── icons/                       # source PNGs used to build the sheet
├── tools/
│   ├── build_store.py               # regenerates the .unistore + .t3x
│   ├── github_apps.json             # data-driven entries for GitHub-sourced apps
│   ├── gen_readme_table.py          # regenerates this README's app tables
│   ├── validate_store.py            # JSON/structure validation
│   ├── check_urls.py                # verifies every download URL is live
│   └── download_urls.txt            # URL list produced by the build
├── assets/                          # banner + images
├── pinky-store-qr.png               # QR code for the store URL
└── README.md
```

</details>

<details>
<summary><b>🔗 Store URLs (copy these)</b></summary>

| File | URL |
|------|-----|
| Store | `https://raw.githubusercontent.com/pinkythegawd/pinky-unistore/main/unistore/pinky-store.unistore` |
| Icon sheet | `https://raw.githubusercontent.com/pinkythegawd/pinky-unistore/main/icons/pinky-store.t3x` |
| Info JSON | `https://raw.githubusercontent.com/pinkythegawd/pinky-unistore/main/unistore/pinky-store-info.json` |

</details>

---

## 🔥 Troubleshooting

<details>
<summary><b>❓ The store doesn't appear</b></summary>

- Check the URL was typed exactly (no trailing space or comma)
- It must be the **raw** `.unistore` file — viewing it on GitHub shows JSON
- Select the store list → **Refresh**

</details>

<details>
<summary><b>❓ A specific download fails</b></summary>

- You may still be running an old store revision — press **Refresh** (a higher
  `revision` makes Universal-Updater re-download automatically)
- Check your 3DS has Wi-Fi and enough free SD space
- GitHub occasionally rate-limits — try again a few minutes later

</details>

<details>
<summary><b>❓ A CIA won't install</b></summary>

- Installing CIAs requires custom firmware (Luma3DS) plus FBI (also available
  **in this store**)
- System tools like GodMode9, Omni10 or SatellaZone unpack files — read the
  entry's release notes inside Universal-Updater for the target paths

</details>

<details>
<summary><b>❓ Icons look wrong or blank</b></summary>

- Make sure the icon sheet (~4 MB `pinky-store.t3x`) downloaded fully into
  `/3ds/Universal-Updater/stores/`
- Delete the cached sheet from the SD card and press **Refresh** to re-download

</details>

---

## 📜 Changelog

| Revision | Version | Highlights |
|----------|---------|------------|
| **12** | 2.4 | BrewShop, CozyDock & LayerForge **removed from the store** (the CIAs corrupted a console's HOME Menu; they'll return once rebuilt) |
| **11** | 2.3.2 | 🌸 BrewShop CIA rebuilt and restored (both CIA & 3DSX back on the store) |
| **10** | 2.3.1 | 🌸 BrewShop, CozyDock & LayerForge temporarily switched to 3DSX-only — the original CIA builds crashed the HOME Menu; 3DSX + SMDH installs are safe |
| **9** | 2.3 | +7 storefront & tool apps: freeShop, Ghost eShop, redShop NDS, Themezer, plus Pinky's own BrewShop, CozyDock and LayerForge |
| **8** | 2.2 | Glitched Plex3DS icon replaced with official Plex banner art; AO3 & ReSharp3DS icons also fixed (see commit history) |
| **7** | 2.1.1 | README redesign, version-string cleanup, mirror store sync |
| **6** | 2.1 | +74 GitHub-sourced apps (RetroBrew, Whats3DS, TriCord, Telegram, LocalSend 3DS, Plex3DS, Scratch on 3DS…) — unique icon per app, 1024px atlas |
| **5** | 2.0.4 | hShop & Homebrew Launcher icons corrected |
| **4** | 2.0.3 | Every app got a unique icon (46 → 46 one-to-one) |
| **3** | 2.0.2 | Icon sheet sprite order fixed (scrambled icons on hardware) |
| **2** | 2.0.0 | Full rebuild — all URLs verified, real icon sheet shipped, dead apps removed |
| **1** | 1.0.0 | Initial auto-generated catalog (unverified links — the reason for the rebuild) |

---

## 🙏 Credits

- Store format, docs & tooling inspiration: [Universal-Team](https://universal-team.net/) — [Universal-Updater](https://github.com/Universal-Team/Universal-Updater), [Universal-DB](https://db.universal-team.net/)
- App metadata sourced from Universal-DB (credited per their data terms) and each upstream project's own releases
- **Every homebrew app belongs to its respective author** — this store just points at their work

<div align="center">

Made with 💗 by **MikePinku** ([@pinkythegawd](https://github.com/pinkythegawd))

<sub>MIT licensed · star ⭐ the repo if the store helps you!</sub>

</div>
