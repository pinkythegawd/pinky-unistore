# Screenshots Directory

This directory contains screenshots for applications in the UniStore.

---

## Structure

```
screenshots/
├── app-name-1/
│   ├── screenshot1.png
│   ├── screenshot2.png
│   └── ...
├── app-name-2/
│   └── ...
└── ...
```

---

## Screenshot Specifications

- **Resolution**: 400x240 (top screen) or 320x240 (bottom screen)
- **Format**: PNG
- **Max Size**: Keep under 500KB each for faster loading

---

## Adding Screenshots

1. Create a folder for your app (use lowercase, hyphenated name)
2. Add PNG screenshots
3. Reference in the UniStore:

```json
"info": {
    "screenshots": [
        {
            "description": "Main menu",
            "url": "https://raw.githubusercontent.com/pinkythegawd/pinky-unistore/main/assets/images/screenshots/app-name/screenshot1.png"
        },
        {
            "description": "Gameplay",
            "url": "https://raw.githubusercontent.com/pinkythegawd/pinky-unistore/main/assets/images/screenshots/app-name/screenshot2.png"
        }
    ]
}
```

---

## URL Format

```
https://raw.githubusercontent.com/USERNAME/REPO/main/assets/images/screenshots/APP_NAME/SCREENSHOT.png
```

---

**Created by pinkythegawd (MikePinku)**
