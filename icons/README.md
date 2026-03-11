# Icon Sheet (T3X) Directory

This directory contains the icon sprite sheet for the UniStore.

---

## File

- `pinky-store.t3x` - Main icon sprite sheet

---

## Icon Specifications

- **Size**: 48x48 pixels per icon
- **Format**: T3X (Nintendo 3DS texture format)
- **Total Icons**: 59 (as of revision 1)

---

## Icon Index Mapping (0-58)

| Index | App Name | Description |
|-------|----------|-------------|
| 0 | FBI | Title manager |
| 1 | Checkpoint | Save manager |
| 2 | Homebrew Launcher | HB launcher |
| 3 | Anemone3DS | Theme manager |
| 4 | JKSM | Save manager |
| 5 | Luma3DS Updater | CFW updater |
| 6 | 3DShell | File manager |
| 7 | GodMode9 | File browser |
| 8 | CTRMusic | Music player (exclusive) |
| 9 | Pinky's Homebrew Toolkit | Tools collection (exclusive) |
| 10 | mGBA | GBA emulator |
| 11 | RetroArch | Multi-system emulator |
| 12 | TWiLight Menu++ | DS menu |
| 13 | NXShell | File manager |
| 14 | Universal-Updater | This app! |
| 15 | FTPD | FTP server |
| 16 | GYTB | Badge manager |
| 17 | 3DSController | PC controller |
| 18 | Cthulhu | Play time manager |
| 19 | DSP1 | DSP dumper |
| 20 | hShop (3hs) | eShop alternative |
| 21 | Pretendo (Nimbus) | Online play |
| 22 | Snes9x for 3DS | SNES emulator |
| 23 | PicoDrive for 3DS | Genesis emulator |
| 24 | DaedalusX64 | N64 emulator |
| 25 | Video Player for 3DS | MP4 player |
| 26 | ctrmus | Music player |
| 27 | Notepad3DS | Text editor |
| 28 | 3DSident | System info |
| 29 | Playcoin | Coin modifier |
| 30 | Recovery Tool 3DS | NAND backup/restore |
| 31 | QR Web Installer | QR code installer |
| 32 | BootNTR Selector | NTR CFW launcher |
| 33 | Themely | Theme manager |
| 34 | TIKdevil | Ticket installer |
| 35 | tikSweep | Ticket cleaner |
| 36 | TinyFormat | System formatter |
| 37 | UpdateSuppresser | Update nag remover |
| 38 | NotifyMii | Notification manager |
| 39 | Quick Reboot | Reboot utility |
| 40 | NinjaCam | Silent camera |
| 41 | PHBank | Pokemon Bank |
| 42 | BlargSNES | SNES emulator |
| 43 | GameYob | GB/GBC emulator |
| 44 | CHIP-3DS | CHIP-8 emulator |
| 45 | 3DNES | NES emulator |
| 46 | LimePlayer3DS | Music player |
| 47 | FourthTube | YouTube client |
| 48 | Manga Reader | Manga reader |
| 49 | Vice3DS | C64 emulator |
| 50 | Pomegranate | Homebrew browser |
| 51 | FourthTube (erievs fork) | YouTube client (fork) |
| 52 | Nintendo Video Revamped | Nintendo Video player |
| 53 | FirmMux | FIRM multiplexer |
| 54 | 3DS Storefront | Homebrew storefront |
| 55 | Thenaya | Amiibo tool |
| 56 | FBI Reloaded | Title manager |
| 57 | level256 Installer | CFW installer |
| 58 | SatellaZone | StreetPass relay |

---

## Creating a T3X File

### Prerequisites

Install devkitPro tools:
```bash
# Windows (with devkitPro installed)
# tex3ds is included in the devkitPro installation

# macOS/Linux
sudo dkp-pacman -S 3ds-dev
```

### Method 1: Using tex3ds

1. Create a sprite sheet PNG with icons arranged in a grid
2. Each icon should be 48x48 pixels
3. Run tex3ds:
   ```bash
   tex3ds -i icons.png -o icons.t3x -f rgba8888
   ```

### Method 2: Using Existing Tools

- **3DS Icon Tools**: Community-made tools for icon creation
- **GIMP/Photoshop**: Create sprite sheets manually
- **Online converters**: Some community tools exist

### Sprite Sheet Layout (59 icons)

For 59 icons, use a 10x6 grid (10 columns, 6 rows) = 480x288 pixels

```
[00][01][02][03][04][05][06][07][08][09]
[10][11][12][13][14][15][16][17][18][19]
[20][21][22][23][24][25][26][27][28][29]
[30][31][32][33][34][35][36][37][38][39]
[40][41][42][43][44][45][46][47][48][49]
[50][51][52][53][54][55][56][57][58][--]
```

Each cell is 48x48 pixels.

---

## Without Icons

If you don't want to use icons, set `icon_index` to `-1` in your app entries:

```json
"info": {
    "icon_index": -1
}
```

---

## Resources

- [Universal-Team Wiki - Sprite Sheet](https://github.com/Universal-Team/Universal-Updater/wiki/Sprite-sheet)
- [3DS Homebrew Discord](https://discord.gg/C29hYvh)

---

**Created by pinkythegawd (MikePinku)**
