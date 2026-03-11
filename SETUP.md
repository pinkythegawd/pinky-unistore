# Setup Guide for Pinky's UniStore

This guide will walk you through setting up and hosting your own Universal Updater store.

---

## Table of Contents

1. [Prerequisites](#prerequisites)
2. [Quick Start](#quick-start)
3. [GitHub Setup](#github-setup)
4. [Customizing Your Store](#customizing-your-store)
5. [Adding Applications](#adding-applications)
6. [Creating Icon Sheets](#creating-icon-sheets)
7. [Testing Your Store](#testing-your-store)
8. [Publishing Updates](#publishing-updates)
9. [Advanced Configuration](#advanced-configuration)

---

## Prerequisites

- A GitHub account (free)
- Basic understanding of JSON
- Text editor (VS Code, Notepad++, etc.)
- A Nintendo 3DS with CFW and Universal Updater installed

---

## Quick Start

### 1. Fork/Clone This Repository

```bash
# Clone the repository
git clone https://github.com/pinkythegawd/pinky-unistore.git

# Or fork it on GitHub and clone your fork
git clone https://github.com/YOUR_USERNAME/pinky-unistore.git
```

### 2. Update Store Information

Edit `unistore/pinky-store.unistore` and update the `storeInfo` section:

```json
"storeInfo": {
    "title": "Your Store Name",
    "author": "Your Name",
    "description": "Your store description",
    "file": "your-store.unistore",
    "url": "https://raw.githubusercontent.com/YOUR_USERNAME/REPO/main/unistore/your-store.unistore",
    "sheetURL": "https://raw.githubusercontent.com/YOUR_USERNAME/REPO/main/icons/your-store.t3x",
    "sheet": "your-store.t3x",
    "version": 3,
    "revision": 1
}
```

### 3. Rename Files (Optional)

Rename files to match your store name:
- `unistore/pinky-store.unistore` → `unistore/your-store.unistore`
- `icons/pinky-store.t3x` → `icons/your-store.t3x`

### 4. Push to GitHub

```bash
git add .
git commit -m "Initial store setup"
git push origin main
```

### 5. Get Your Store URL

1. Go to your repository on GitHub
2. Navigate to your `.unistore` file
3. Click the **"Raw"** button
4. Copy the URL - this is your store URL

### 6. Add to Universal Updater

1. Open Universal Updater on your 3DS
2. Go to Settings → Select UniStore
3. Press + and choose "Enter URL"
4. Paste your store URL

---

## GitHub Setup

### Creating a New Repository

1. Go to [GitHub](https://github.com)
2. Click **"New Repository"**
3. Name it (e.g., `my-unistore`)
4. Make it **Public**
5. Check **"Add a README file"**
6. Click **"Create repository"**

### Repository Structure

```
my-unistore/
├── .github/
│   └── workflows/          # GitHub Actions (optional)
├── unistore/
│   └── my-store.unistore   # Main store file
├── icons/
│   └── my-store.t3x        # Icon sheet (optional)
├── assets/
│   └── images/
│       └── screenshots/    # Screenshots (optional)
├── README.md               # Documentation
├── LICENSE                 # License file
├── CONTRIBUTING.md         # Contribution guide
└── SETUP.md               # This file
```

### Enabling GitHub Pages (Optional)

For a cleaner URL:

1. Go to repository **Settings**
2. Click **Pages** in the sidebar
3. Under "Source", select **Deploy from a branch**
4. Select **main** branch and **/(root)** folder
5. Click **Save**
6. Your store will be at:
   ```
   https://YOUR_USERNAME.github.io/REPO/unistore/my-store.unistore
   ```

---

## Customizing Your Store

### Changing Store Name

Edit these fields in `storeInfo`:

```json
"title": "My Awesome Store",
"author": "Your Name",
"description": "Description of your store"
```

### Updating URLs

After changing your GitHub username or repository name:

```json
"url": "https://raw.githubusercontent.com/NEW_USERNAME/NEW_REPO/main/unistore/my-store.unistore",
"sheetURL": "https://raw.githubusercontent.com/NEW_USERNAME/NEW_REPO/main/icons/my-store.t3x"
```

### Adding a Background Image

1. Create a 400x214 pixel image
2. Add it to your T3X icon sheet at index 0
3. Set in `storeInfo`:
   ```json
   "bg_index": 0,
   "bg_sheet": 0
   ```

---

## Adding Applications

### Finding App Information

1. Go to the app's GitHub repository
2. Check the latest release
3. Copy the download URLs

### Example: Adding a GitHub Release

```json
{
    "info": {
        "title": "Example App",
        "author": "DeveloperName",
        "description": "A useful homebrew app",
        "version": "1.0.0",
        "category": ["utility"],
        "console": ["3DS"],
        "icon_index": 0,
        "sheet_index": 0,
        "last_updated": "2024-01-01 at 12:00 (UTC)",
        "license": "mit"
    },
    "Download Example.cia": [
        {
            "type": "downloadFile",
            "file": "https://github.com/USER/REPO/releases/download/v1.0.0/Example.cia",
            "message": "Downloading Example.cia...",
            "output": "sdmc:/Example.cia"
        },
        {
            "type": "installCia",
            "file": "/Example.cia",
            "message": "Installing Example.cia..."
        },
        {
            "type": "deleteFile",
            "file": "sdmc:/Example.cia",
            "message": "Cleaning up..."
        }
    ]
}
```

### Getting GitHub Release URLs

1. Go to the repository's **Releases** page
2. Find the asset you want
3. Right-click → **Copy Link Address**
4. Use this URL in your entry

---

## Creating Icon Sheets

### What is a T3X File?

T3X is a texture format used by the 3DS. It stores multiple icons in a single file (sprite sheet).

### Icon Requirements

- Size: 48x48 pixels
- Format: PNG (before conversion)
- Transparent background recommended

### Creating Icons

1. **Design your icons** in any image editor
2. **Save as PNG** with 48x48 resolution
3. **Convert to T3X** using tex3ds

### Using tex3ds

```bash
# Install tex3ds (part of devkitPro)
# On Windows with devkitPro installed:
tex3ds -i icons.png -o icons.t3x -f rgba8888

# icons.png should be a sprite sheet with 48x48 icons arranged in a grid
```

### Creating a Sprite Sheet

Arrange your 48x48 icons in a grid:

```
[Icon0][Icon1][Icon2][Icon3]
[Icon4][Icon5][Icon6][Icon7]
[Icon8][Icon9]...
```

Save as PNG, then convert to T3X.

### Without Icons

If you don't want icons, set:
```json
"icon_index": -1
```

---

## Testing Your Store

### JSON Validation

1. Go to [JSONLint](https://jsonlint.com/)
2. Copy your entire `.unistore` file
3. Paste and validate
4. Fix any errors

### URL Testing

Test each download URL:
```bash
# Using curl
curl -I "https://your-url-here"

# Should return HTTP 200 OK
```

### On 3DS Hardware

1. Add your store to Universal Updater
2. Browse the apps
3. Try downloading and installing
4. Check for any errors

---

## Publishing Updates

### Incrementing Revision

Always increment `revision` when updating:

```json
"storeInfo": {
    "revision": 2  // Was 1, now 2
}
```

### Update Checklist

- [ ] Added/updated app entries
- [ ] Incremented revision number
- [ ] Validated JSON
- [ ] Tested download URLs
- [ ] Updated last_updated dates
- [ ] Committed and pushed changes

### Commit Message Format

```
Add AppName v1.0.0

- Added new utility app
- Updated revision to 2
```

---

## Advanced Configuration

### Multiple Icon Sheets

For many apps, use multiple sheets:

```json
"storeInfo": {
    "sheet": ["sheet1.t3x", "sheet2.t3x"],
    "sheetURL": [
        "https://.../sheet1.t3x",
        "https://.../sheet2.t3x"
    ]
}
```

In app entries:
```json
"icon_index": 5,   // Icon position in sheet
"sheet_index": 1   // Use sheet2.t3x (index 1)
```

### Adding Screenshots

```json
"info": {
    "screenshots": [
        {
            "description": "Main menu",
            "url": "https://your-domain.com/screenshots/app1.png"
        },
        {
            "description": "Gameplay",
            "url": "https://your-domain.com/screenshots/app2.png"
        }
    ]
}
```

### Release Notes

```json
"info": {
    "releasenotes": "Version 1.0.0:\n- New feature\n- Bug fix\n- Improvement"
}
```

Use `\n` for new lines.

### Custom Colors

```json
"info": {
    "color": "#FF5733"
}
```

### Stars/Likes

```json
"info": {
    "stars": 100
}
```

---

## Troubleshooting

### Common Issues

| Issue | Solution |
|-------|----------|
| Store not appearing | Check file extension is `.unistore` |
| JSON errors | Validate at jsonlint.com |
| Downloads fail | Ensure URLs are HTTPS |
| Icons not showing | Verify T3X format and index |
| Installation fails | Check CIA file is valid |

### Getting Help

- [Universal-Updater Wiki](https://github.com/Universal-Team/Universal-Updater/wiki)
- [Universal-Team Discord](https://universal-team.net/discord)
- Open an issue on this repository

---

## Next Steps

1. Customize your store name and description
2. Add your favorite homebrew apps
3. Create custom icons
4. Share your store with the community!

---

**Created by pinkythegawd (MikePinku)**
