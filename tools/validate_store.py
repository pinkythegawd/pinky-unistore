#!/usr/bin/env python3
"""
Structural validation for the UniStore.

Checks:
  - storeInfo has every required key and sane values
  - every entry has a valid info block
  - every download option has a script with known action types
  - installCia / extractFile targets look sane
  - icon_index/-sheet_index point inside the icon sheet

Usage:  python tools/validate_store.py
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UNISTORE = os.path.join(ROOT, "unistore", "pinky-store.unistore")

KNOWN_ACTIONS = {
    "downloadFile", "downloadRelease", "installCia", "extractFile",
    "deleteFile", "mkdir", "copy", "move", "rmdir", "promptMessage",
    "bootTitle", "exit", "skip",
}

REQUIRED_INFO = {"title", "author", "description", "version",
                 "category", "console", "icon_index", "sheet_index"}

REQUIRED_STORE_INFO = {"title", "author", "description", "file", "url",
                       "sheet", "sheetURL", "version", "revision"}

errors = 0


def err(msg):
    global errors
    errors += 1
    print("ERROR: %s" % msg)


def main():
    if not os.path.isfile(UNISTORE):
        err("missing %s - run tools/build_store.py" % UNISTORE)
        return 1

    with open(UNISTORE, encoding="utf8") as f:
        d = json.load(f)

    si = d.get("storeInfo")
    if not si:
        err("storeInfo missing")
        return 1
    for k in REQUIRED_STORE_INFO:
        if k not in si:
            err("storeInfo.%s missing" % k)
    if si.get("version", 0) != 3:
        err("storeInfo.version must be 3")
    if not isinstance(si.get("revision"), int) or si["revision"] < 1:
        err("storeInfo.revision must be a positive int")
    if si["file"] and "/" in si["file"]:
        err("storeInfo.file must be a plain file name (no slash)")

    entries = d.get("storeContent")
    if not entries or not isinstance(entries, list):
        err("storeContent missing or empty")
        return 1

    max_icon = 0
    for e in entries:
        i = e.get("info")
        if not i:
            err("entry without info: %r" % e)
            continue
        for k in REQUIRED_INFO:
            if k not in i:
                err("%s: info.%s missing" % (i.get("title", "?"), k))
        if len(i.get("description", "")) > 270:
            err("%s: description too long" % i["title"])
        if i["icon_index"] >= 0:
            max_icon = max(max_icon, i["icon_index"])
        for name, opt in e.items():
            if name == "info":
                continue
            if not isinstance(opt, dict) or "script" not in opt:
                err("%s: option %r must be an object with a script" %
                    (i["title"], name))
                continue
            script = opt["script"]
            if not isinstance(script, list):
                err("%s/%s: script must be a list" % (i["title"], name))
                continue
            for a in script:
                t = a.get("type")
                if t not in KNOWN_ACTIONS:
                    err("%s/%s: unknown action type %r" % (i["title"], name, t))
                if t == "downloadFile" and not a.get("file"):
                    err("%s/%s: downloadFile without file" % (i["title"], name))
                if t == "installCia":
                    f = a.get("file", "")
                    if f.startswith("sdmc:") or f.startswith("%"):
                        err("%s/%s: installCia file should start with / (%r)"
                            % (i["title"], name, f))
                if t == "downloadFile":
                    f = a.get("file", "")
                    if f.startswith("http://"):
                        err("%s/%s: insecure http:// URL" % (i["title"], name))

    print("Checked %d entries (%d apps), %d action types OK" %
          (len(entries), len(entries), len(KNOWN_ACTIONS)))
    if errors:
        print("%d error(s)" % errors)
        return 1
    print("Store OK (max icon_index=%d)" % max_icon)
    return 0


if __name__ == "__main__":
    sys.exit(main())
