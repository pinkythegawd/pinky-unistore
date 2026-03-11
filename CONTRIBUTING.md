# Contributing to Pinky's UniStore

Thank you for your interest in contributing! This guide will help you add new applications to the store.

---

## How to Add a New App

### Step 1: Gather Information

Before adding an app, collect the following:

- **App Name**: The official title
- **Author**: Developer name or team
- **Version**: Current version number
- **Description**: Short description (< 270 characters)
- **Download URL**: Direct link to the file (must be HTTPS)
- **License**: Software license (e.g., GPL-3.0, MIT)
- **Category**: One or more categories
- **Last Updated**: Release date

### Step 2: Choose the Right Category

Available categories:
- `utility` - Tools and utilities
- `emulator` - Game emulators
- `game` - Games
- `cfw` - Custom firmware tools
- `customization` - Themes, badges, etc.
- `media` - Music, video players
- `tools` - Development tools

### Step 3: Create the Entry

Add a new object to the `storeContent` array in `unistore/pinky-store.unistore`:

```json
{
    "info": {
        "title": "App Name",
        "author": "Developer Name",
        "description": "Brief description here",
        "version": "1.0.0",
        "category": ["utility"],
        "console": ["3DS"],
        "icon_index": 15,
        "sheet_index": 0,
        "last_updated": "2024-01-01 at 12:00 (UTC)",
        "license": "gpl-3.0",
        "releasenotes": "Initial release"
    },
    "Download App.cia": [
        {
            "type": "downloadFile",
            "file": "https://github.com/USER/REPO/releases/download/v1.0.0/App.cia",
            "message": "Downloading App.cia...",
            "output": "sdmc:/App.cia"
        },
        {
            "type": "installCia",
            "file": "/App.cia",
            "message": "Installing App.cia..."
        },
        {
            "type": "deleteFile",
            "file": "sdmc:/App.cia",
            "message": "Cleaning up..."
        }
    ],
    "Download App.3dsx": [
        {
            "type": "downloadFile",
            "file": "https://github.com/USER/REPO/releases/download/v1.0.0/App.3dsx",
            "message": "Downloading App.3dsx...",
            "output": "%3DSX%/App.3dsx"
        }
    ]
}
```

### Step 4: Update Revision

Increment the `revision` number in `storeInfo`:

```json
"storeInfo": {
    "revision": 2  // Increment this number
}
```

### Step 5: Validate JSON

Before submitting, validate your JSON:

1. Go to [JSONLint](https://jsonlint.com/)
2. Paste your entire `.unistore` file
3. Click "Validate JSON"
4. Fix any errors

### Step 6: Submit

Submit a pull request with:
- Clear description of the added app
- Link to the app's official repository
- Confirmation that the app works on 3DS

---

## Entry Templates

### CIA-Only App

```json
{
    "info": {
        "title": "App Name",
        "author": "Developer",
        "description": "Description here",
        "version": "1.0.0",
        "category": ["utility"],
        "console": ["3DS"],
        "icon_index": -1,
        "last_updated": "2024-01-01 at 12:00 (UTC)",
        "license": "mit"
    },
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
}
```

### 3DSX-Only App

```json
{
    "info": {
        "title": "App Name",
        "author": "Developer",
        "description": "Description here",
        "version": "1.0.0",
        "category": ["utility"],
        "console": ["3DS"],
        "icon_index": -1,
        "last_updated": "2024-01-01 at 12:00 (UTC)",
        "license": "mit"
    },
    "Download App.3dsx": [
        {
            "type": "downloadFile",
            "file": "URL",
            "output": "%3DSX%/App.3dsx"
        }
    ]
}
```

### FIRM Payload (for Luma3DS)

```json
{
    "info": {
        "title": "Payload Name",
        "author": "Developer",
        "description": "Description here",
        "version": "1.0.0",
        "category": ["cfw"],
        "console": ["3DS"],
        "icon_index": -1,
        "last_updated": "2024-01-01 at 12:00 (UTC)",
        "license": "gpl-3.0"
    },
    "Download Payload": [
        {
            "type": "downloadFile",
            "file": "https://example.com/payload.zip",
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
}
```

### Both CIA and 3DSX

```json
{
    "info": {
        "title": "App Name",
        "author": "Developer",
        "description": "Description here",
        "version": "1.0.0",
        "category": ["utility"],
        "console": ["3DS"],
        "icon_index": -1,
        "last_updated": "2024-01-01 at 12:00 (UTC)",
        "license": "mit"
    },
    "Download App.cia": [
        {
            "type": "downloadFile",
            "file": "URL_TO_CIA",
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
    ],
    "Download App.3dsx": [
        {
            "type": "downloadFile",
            "file": "URL_TO_3DSX",
            "output": "%3DSX%/App.3dsx"
        }
    ]
}
```

---

## Guidelines

### App Requirements

- Must be actual 3DS/DS homebrew
- Must be legal (no copyrighted material)
- Download links must be HTTPS
- Prefer GitHub releases for stability

### Description Guidelines

- Keep under 270 characters
- Be clear and concise
- Mention key features
- No excessive punctuation

### Version Format

Use semantic versioning when possible:
- `v1.0.0` or `1.0.0`
- `v2.1.0-beta`
- `r123` (for revision-based)

### Date Format

Use the standard format:
```
YYYY-MM-DD at HH:MM (UTC)
```

Example:
```
2024-03-10 at 14:30 (UTC)
```

---

## Testing

Before submitting, test your entry:

1. Validate JSON syntax
2. Verify download URLs work
3. Test on actual 3DS hardware if possible
4. Check that categories are correct

---

## Questions?

Open an issue if you need help!

---

**Created by pinkythegawd (MikePinku)**
