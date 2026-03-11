# Pinky's Custom Universal Updater Store

![Version](https://img.shields.io/badge/version-1.0.0-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Platform](https://img.shields.io/badge/platform-3DS%2F2DS-red.svg)

A custom Universal Updater store featuring exclusive homebrew applications, tools, and utilities for Nintendo 3DS/2DS systems.

---

## Created by

**pinkythegawd (MikePinku)**

GitHub: [@pinkythegawd](https://github.com/pinkythegawd)

---

## Table of Contents

- [What is This?](#what-is-this)
- [Features](#features)
- [Included Applications](#included-applications)
- [How to Add This Store to Universal Updater](#how-to-add-this-store-to-universal-updater)
- [Hosting Your Own Store](#hosting-your-own-store)
- [Store Structure](#store-structure)
- [Creating Custom Entries](#creating-custom-entries)
- [Available Categories](#available-categories)
- [Script Actions Reference](#script-actions-reference)
- [Path Variables](#path-variables)
- [Icon Sheet (T3X)](#icon-sheet-t3x)
- [Troubleshooting](#troubleshooting)
- [License](#license)
- [Credits](#credits)

---

## What is This?

This is a **custom UniStore** (Universal Updater Store) for the Nintendo 3DS/2DS homebrew application [Universal Updater](https://github.com/Universal-Team/Universal-Updater). It allows you to distribute and install homebrew applications through an easy-to-use graphical interface.

A UniStore is essentially a JSON file with a `.unistore` extension that contains:
- Store metadata (name, author, description)
- Application entries with download information
- Installation scripts for each application
- Icon references for visual identification

---

## Features

- **59 Homebrew Applications** - Carefully curated selection of useful 3DS homebrew
- **Exclusive Content** - Custom builds and exclusive apps by pinkythegawd
- **Easy Installation** - One-click download and install through Universal Updater
- **Multiple Formats** - Support for CIA, 3DSX, and FIRM files
- **Regular Updates** - Revision tracking for automatic update notifications
- **Categorized** - Apps organized by category for easy browsing
- **Beginner-Friendly** - Simple structure for easy expansion

---

## Included Applications (59 Total)

### Utilities (35)
| App | Author | Description |
|-----|--------|-------------|
| FBI | Steveice10 | Open source title manager for 3DS |
| Checkpoint | FlagBrew | Fast and simple save manager |
| Homebrew Launcher | fincs | Official homebrew launcher |
| JKSM | J-D-K | Advanced save manager |
| Luma3DS Updater | KunoichiZ | Update Luma3DS CFW easily |
| 3DShell | joel16 | Multi-purpose file manager |
| NXShell | joel16 | Modern file manager |
| Universal-Updater | Universal-Team | The app you're using! |
| FTPD | mtheall | FTP server for wireless file access |
| 3DSController | CTurt | Use 3DS as a PC game controller |
| Cthulhu | Ryuzaki_MrL | Manage play time and step history |
| hShop (3hs) | hShop Team | Alternative eShop client |
| Pretendo (Nimbus) | Pretendo Network | Nintendo Network replacement for online play |
| Notepad3DS | Maeve | Simple text editor |
| 3DSident | joel16 | Display detailed system information |
| Playcoin | MrCheeze | Modify your Play Coin count |
| Recovery Tool 3DS | joel16 | Backup/restore NAND data |
| QR Web Installer | ksanislo | Install CIAs from QR codes |
| TIKdevil | Kyraminol | Batch ticket installer |
| tikSweep | DanTheMan827 | Remove unused tickets |
| TinyFormat | javimadgit | Format system memory |
| UpdateSuppresser | Giantblargg | Remove update nag |
| NotifyMii | Ryuzaki_MrL | Notification manager |
| Quick Reboot | AlbertoSONIC | Quick reboot utility |
| Pomegranate | sheepy0125 | Modern homebrew browser |
| 3DS Storefront | Drake-Rochelle | Alternative homebrew storefront |
| Thenaya | HiddenRamblings | Amiibo cloning and backup tool |
| FBI Reloaded | TheRealZora | Enhanced FBI with more features |
| SatellaZone | Aftendo | StreetPass Relay Zone alternative |

### Customization (3)
| App | Author | Description |
|-----|--------|-------------|
| Anemone3DS | astronautlevel2 | Theme and badge manager |
| GYTB | MrCheeze | Create and install custom badges |
| Themely | erman1337 | Modern theme manager |

### CFW Tools (8)
| App | Author | Description |
|-----|--------|-------------|
| GodMode9 | d0k3 | Ultimate file browser and dumper |
| DSP1 | zoogie | Dump DSP firmware for homebrew audio |
| Recovery Tool 3DS | joel16 | Backup/restore NAND data |
| BootNTR Selector | Nanquitas | Launch NTR CFW |
| TinyFormat | javimadgit | Format system memory |
| FirmMux | nextcode4u | FIRM payload multiplexer |
| level256 Installer | Tekito-256 | CFW tools installer |

### Emulators (12)
| App | Author | Description |
|-----|--------|-------------|
| mGBA | endrift | Game Boy Advance emulator |
| RetroArch | libretro | Multi-system emulator frontend |
| TWiLight Menu++ | DS-Homebrew | DS games on 3DS |
| Snes9x for 3DS | bubble2k16 | Super Nintendo emulator |
| PicoDrive for 3DS | bubble2k16 | Sega Genesis/Mega Drive emulator |
| DaedalusX64 | MasterFeizz | Nintendo 64 emulator |
| BlargSNES | DiscostewSM | Alternative SNES emulator |
| GameYob | Drenn | Game Boy/Game Boy Color emulator |
| CHIP-3DS | xerpi | CHIP-8 emulator |
| 3DNES | St4rk | NES emulator with 3D effects |
| Vice3DS | rsn8887 | Commodore 64 emulator |

### Media (10)
| App | Author | Description |
|-----|--------|-------------|
| CTRMusic | pinkythegawd | Custom music player with visualizations |
| Video Player for 3DS | Core 2 Extreme | Play MP4 videos on your 3DS |
| ctrmus | Mahyar Koshkouei | Lightweight music player |
| NinjaCam | Rinnegatamante | Silent camera app |
| LimePlayer3DS | Oreo639 | Lightweight music player |
| FourthTube | Core 2 Extreme | YouTube client for 3DS |
| Manga Reader | bartus | Read manga on your 3DS |
| FourthTube (erievs fork) | erievs | Enhanced YouTube client |
| Nintendo Video Revamped | supersonicrainboom | Enhanced Nintendo Video player |

### Game (1)
| App | Author | Description |
|-----|--------|-------------|
| PHBank | Gocario | Pokemon Homebrew Bank |

### Exclusive (by pinkythegawd)
| App | Version | Description |
|-----|---------|-------------|
| CTRMusic | 1.0.0 | Custom music player with visualizations |
| Pinky's Homebrew Toolkit | 2.1.0 | Collection of useful system tools |

---

## How to Add This Store to Universal Updater

### Method 1: Direct URL Entry

1. Open **Universal Updater** on your 3DS
2. Go to **Settings** (gear icon)
3. Select **"Select UniStore"**
4. Press the **+ (plus)** button
5. Choose **"Enter URL"**
6. Enter the following URL:
   ```
   https://raw.githubusercontent.com/pinkythegawd/pinky-unistore/main/unistore/pinky-store.unistore
   ```
7. Press **OK**
8. The store will download and appear in your list

### Method 2: QR Code Scan

1. Open **Universal Updater**
2. Go to **Settings** → **"Select UniStore"**
3. Press the **+ (plus)** button
4. Choose **"Scan QR Code"**
5. Scan the QR code below:

![Pinky's Store QR Code](pinky-store-qr.png)

**Store URL:** `https://raw.githubusercontent.com/pinkythegawd/pinky-unistore/main/unistore/pinky-store.unistore`

### Method 3: Manual File Placement

1. Download the `pinky-store.unistore` file
2. Place it in the following directory on your SD card:
   ```
   sdmc:/3ds/Universal-Updater/stores/
   ```
3. Restart Universal Updater
4. The store should appear in your list

---

## Hosting Your Own Store

### Option 1: GitHub (Recommended)

1. **Create a GitHub Repository**
   ```bash
   # Create a new repository on GitHub
   # Name it something like "pinky-unistore"
   ```

2. **Upload Your Files**
   - Upload `pinky-store.unistore` to the repository
   - Organize icons in an `icons/` folder
   - Add screenshots in `assets/images/screenshots/`

3. **Get the Raw URL**
   - Navigate to your `.unistore` file on GitHub
   - Click **"Raw"** button
   - Copy the URL (it should look like):
     ```
     https://raw.githubusercontent.com/USERNAME/REPO/main/unistore/pinky-store.unistore
     ```

4. **Update storeInfo URL**
   - Edit the `url` field in your `.unistore` file to match your raw URL
   - Update the `sheetURL` for your icon sheet

### Option 2: GitHub Pages (For Custom Domain)

1. Enable GitHub Pages in your repository settings
2. Choose the main branch as source
3. Your files will be accessible at:
   ```
   https://USERNAME.github.io/REPO/unistore/pinky-store.unistore
   ```

### Option 3: Other Hosting Services

You can host your UniStore on any web service that:
- Serves files over HTTPS (required for 3DS)
- Provides direct file access
- Has reliable uptime

**Compatible Services:**
- GitLab (raw files)
- Bitbucket
- Netlify
- Vercel
- Any CDN (Cloudflare, etc.)
- Your own web server

---

## Store Structure

```
pinky-unistore/
├── unistore/
│   └── pinky-store.unistore    # Main store file (JSON)
├── icons/
│   └── pinky-store.t3x         # Icon sprite sheet (optional)
├── assets/
│   └── images/
│       └── screenshots/        # App screenshots (optional)
├── README.md                   # This file
└── LICENSE                     # License file
```

### The .unistore File Structure

```json
{
    "storeInfo": {
        "title": "Store Name",
        "author": "Your Name",
        "description": "Store description",
        "file": "filename.unistore",
        "url": "https://.../filename.unistore",
        "sheetURL": "https://.../icons.t3x",
        "sheet": "icons.t3x",
        "bg_index": 0,
        "bg_sheet": 0,
        "version": 3,
        "revision": 1
    },
    "storeContent": [
        {
            "info": { /* App metadata */ },
            "Download Option 1": [ /* Actions */ ],
            "Download Option 2": [ /* Actions */ ]
        }
    ]
}
```

---

## Creating Custom Entries

### Basic App Entry Template

```json
{
    "info": {
        "title": "Your App Name",
        "author": "Your Name",
        "description": "Brief description of your app (under 270 chars)",
        "version": "1.0.0",
        "category": ["utility"],
        "console": ["3DS"],
        "icon_index": 0,
        "sheet_index": 0,
        "last_updated": "2024-01-01 at 12:00 (UTC)",
        "license": "mit",
        "releasenotes": "What's new in this version"
    },
    "Download YourApp.cia": [
        {
            "type": "downloadFile",
            "file": "https://github.com/USER/REPO/releases/download/v1.0.0/YourApp.cia",
            "message": "Downloading YourApp.cia...",
            "output": "sdmc:/YourApp.cia"
        },
        {
            "type": "installCia",
            "file": "/YourApp.cia",
            "message": "Installing YourApp.cia..."
        },
        {
            "type": "deleteFile",
            "file": "sdmc:/YourApp.cia",
            "message": "Cleaning up..."
        }
    ]
}
```

### Info Fields Explained

| Field | Required | Description |
|-------|----------|-------------|
| `title` | Yes | App name (displayed and searchable) |
| `author` | Yes | Creator name |
| `description` | Yes | Short description (< 270 chars recommended) |
| `version` | Yes | App version (for update checking) |
| `category` | Yes | Array of categories |
| `console` | Yes | Array: `["3DS"]`, `["DS"]`, or both |
| `icon_index` | No | Icon position in T3X sheet (-1 for none) |
| `sheet_index` | No | Which T3X sheet (0 if only one) |
| `last_updated` | No | Update date for sorting |
| `license` | No | License identifier |
| `releasenotes` | No | Release notes text |
| `screenshots` | No | Array of screenshot objects |
| `stars` | No | Popularity/likes count |
| `color` | No | Background color hex code |

---

## Available Categories

Common categories used in Universal Updater:

- `utility` - Tools and utilities
- `emulator` - Game emulators
- `game` - Games
- `cfw` - Custom firmware tools
- `customization` - Themes, badges, etc.
- `media` - Music, video players
- `tools` - Development tools
- `demo` - Demo applications

---

## Script Actions Reference

Each download option contains an array of actions executed sequentially:

### downloadFile
Download a file from a URL.
```json
{
    "type": "downloadFile",
    "file": "https://example.com/file.cia",
    "message": "Downloading...",
    "output": "sdmc:/file.cia"
}
```

### installCia
Install a CIA file.
```json
{
    "type": "installCia",
    "file": "/file.cia",
    "message": "Installing..."
}
```

### deleteFile
Delete a file.
```json
{
    "type": "deleteFile",
    "file": "sdmc:/file.cia",
    "message": "Cleaning up..."
}
```

### extractFile
Extract a file from an archive.
```json
{
    "type": "extractFile",
    "file": "sdmc:/archive.zip",
    "input": "file.firm",
    "output": "sdmc:/luma/payloads/file.firm",
    "message": "Extracting..."
}
```

### mkdir
Create a directory.
```json
{
    "type": "mkdir",
    "directory": "sdmc:/newfolder"
}
```

### copy
Copy a file.
```json
{
    "type": "copy",
    "file": "sdmc:/source.txt",
    "output": "sdmc:/dest.txt"
}
```

### move
Move/rename a file.
```json
{
    "type": "move",
    "file": "sdmc:/old.txt",
    "output": "sdmc:/new.txt"
}
```

### rmdir
Remove a directory.
```json
{
    "type": "rmdir",
    "directory": "sdmc:/oldfolder"
}
```

### promptMessage
Show a message prompt.
```json
{
    "type": "promptMessage",
    "message": "Installation complete!"
}
```

### bootTitle
Boot a title.
```json
{
    "type": "bootTitle",
    "title": "0x000400000..."
}
```

### exit
Exit Universal Updater.
```json
{
    "type": "exit"
}
```

---

## Path Variables

Universal Updater supports special path variables:

| Variable | Expands To |
|----------|------------|
| `%3DSX%` | `sdmc:/3ds/` |
| `%NDS%` | `sdmc:/nds/` |
| `%GBA%` | `sdmc:/gba/` |
| `%CFG%` | `sdmc:/3ds/Universal-Updater/` |
| `%ROMFS%` | Universal Updater's romfs |

Example usage:
```json
{
    "type": "downloadFile",
    "file": "https://example.com/app.3dsx",
    "output": "%3DSX%/app.3dsx"
}
```

---

## Icon Sheet (T3X)

Icons are stored in a T3X (texture) file, which is a sprite sheet containing multiple 48x48 pixel icons.

### Creating a T3X File

1. **Prepare your icons**: Create 48x48 PNG images
2. **Use tex3ds**: Nintendo's texture conversion tool
3. **Or use existing tools**: Check Universal-Team resources

### Icon Indexing

- Icons are indexed starting from 0
- First icon = index 0, second = index 1, etc.
- Set `icon_index: -1` for apps without icons

### Example Icon Assignment

```json
{
    "info": {
        "title": "My App",
        "icon_index": 5,  // Uses the 6th icon in the sheet
        "sheet_index": 0  // Uses the first (or only) sheet
    }
}
```

---

## Troubleshooting

### Store Not Appearing
- Verify the file has `.unistore` extension
- Check that the JSON is valid (use a JSON validator)
- Ensure the file is in the correct directory

### Downloads Failing
- Verify URLs are HTTPS (HTTP won't work on 3DS)
- Check that download links are direct (not redirects)
- Ensure files are publicly accessible

### Icons Not Showing
- Verify T3X file URL is correct
- Check icon_index matches the actual icon position
- Ensure T3X file is properly formatted

### Installation Errors
- Verify CIA files are valid and signed
- Check available space on SD card
- Ensure CFW is properly installed

### JSON Validation
Use these tools to validate your UniStore:
- [JSONLint](https://jsonlint.com/)
- [JSON Formatter](https://jsonformatter.curiousconcept.com/)

---

## Updating Your Store

1. Increment the `revision` number in `storeInfo`
2. Universal Updater will detect the update automatically
3. Users can manually update by pressing START on your store

---

## License

This UniStore project is provided as-is for educational and homebrew purposes.

Individual applications retain their original licenses:
- Most homebrew: GPL-3.0 or MIT
- Check each app's repository for specific licensing

---

## Credits

### Created by
**pinkythegawd (MikePinku)**

GitHub: [@pinkythegawd](https://github.com/pinkythegawd)

### Special Thanks
- [Universal-Team](https://github.com/Universal-Team) for Universal-Updater and Universal-DB
- All homebrew developers featured in this store
- The Nintendo 3DS homebrew community

### Resources
- [Universal-Updater Wiki](https://github.com/Universal-Team/Universal-Updater/wiki)
- [Universal-DB](https://db.universal-team.net/)
- [3DS Hacks Guide](https://3ds.hacks.guide/)

---

## Support

For questions, issues, or suggestions:
- Open an issue on this repository
- Contact: pinkythegawd on GitHub

---

**Happy Homebrewing!** 🎮

*Created with love by pinkythegawd (MikePinku)*
