#!/usr/bin/env python3
"""
Build script for Pinky's UniStore.

Generates:
  - unistore/pinky-store.unistore  (main store file)
  - unistore/pinky-store-info.json (store metadata, refreshed each build)
  - icons/pinky-store.t3x          (icon sprite sheet, tex3ds-compatible)

Every download URL in APPS is a direct link that must stay reachable
(verify with:  python tools/check_urls.py).

Requires: pillow  (pip install pillow)

Usage:  python tools/build_store.py [--apps-only]
        --apps-only   rebuild the .unistore without regenerating the .t3x
"""
import datetime
import json
import math
import os
import struct
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = "https://raw.githubusercontent.com/pinkythegawd/pinky-unistore/main"

REVISION = 11

# ---------------------------------------------------------------------------
# Icon order (icons/icons/<name>.png, 48x48) -> icon_index in the sprite sheet
# ---------------------------------------------------------------------------
ICONS = [
    "3dscontroller", "3dsident", "3dshell", "3hs", "anemone3ds",
    "bootntr", "checkpoint", "cthulhu", "ctrmus", "daedalusx64",
    "dsp1", "fastplaycoin", "fbi", "fbireloaded", "firmmux",
    "fourthtube", "ftpd", "gameyob", "godmode9", "gytb",
    "hbl", "jksm", "level256", "limeplayer", "lumaupdater", "mgba", "nimbus",
    "notepad3ds", "notifymii", "picodrive", "pomegranate", "quickreboot",
    "recovery", "retroarch", "satellazone", "snes9x", "storefront",
    "thenaya", "tikdevil", "tiksweep", "tinyformat", "twilightmenu", "univup",
    "updatesuppressor", "vice3ds", "videoplayer",
    "retrobrew", "pocketpkmn", "firetvremote", "ftb", "fbifrench",
    "recorder3ds", "tomodachi", "3dsdl", "savesync", "nsa",
    "cement", "cloudpoint", "ntrhr", "romm", "gamevault",
    "glyph3d", "dirstat", "localsend", "sysmon", "hbmenu",
    "drop3ds", "padtest", "ctgp7mm", "uc2", "bandolero3ds",
    "cartfixer", "dsrpc", "spotibacan", "plex3ds", "ctr64",
    "ao33ds", "speedyftp", "dualplex3ds", "whats3ds", "omni10",
    "daemoon", "descry", "rokuremote", "chatnow", "magicdraw",
    "gmaps3ds", "aurorachat", "noteroom", "tricord", "resharp",
    "scratch", "booru3ds", "dingplay", "nightclock", "telegram3ds",
    "lynx3ds", "pocketcompiler", "cybercamera", "tor3ds", "pixelpix",
    "ctgp7launcher", "line3ds", "friendmii", "soundshell", "topos",
    "streamu", "pandaflow", "cyberplayer", "szmy", "mivf",
    "canary3ds", "dstp", "cloudsmusic", "spotify3ds", "aurorainstall",
    "plustendo", "pictorelay", "indigo", "comet",
    "freeshop", "ghosteshop", "themezer", "redshopnds", "brewshop", "cozydock", "layerforge",
]
ICON_INDEX = {name: i for i, name in enumerate(ICONS)}

STORE_URL = RAW + "/unistore/pinky-store.unistore"
SHEET_URL = RAW + "/icons/pinky-store.t3x"

# ---------------------------------------------------------------------------
# Store content
# ---------------------------------------------------------------------------


def entry(info, options):
    """A storeContent entry: info dict + download options."""
    e = {"info": dict(info)}
    for name, script in options.items():
        e[name] = {"script": script}
    return e


def nk(name):
    return name  # short alias


def cia_option(url, name, msg=None):
    return [
        {"type": "downloadFile", "file": url, "output": "/" + name,
         "message": msg or "Downloading %s..." % name},
        {"type": "installCia", "file": "/" + name,
         "message": "Installing %s..." % name},
        {"type": "deleteFile", "file": "/" + name, "message": "Cleaning up..."},
    ]


def three_dsx_option(url, name):
    return [{
        "type": "downloadFile", "file": url, "output": "%3DSX%/" + name,
        "message": "Downloading %s..." % name,
    }]


def zip_extract_option(zip_url, zip_name, pulls):
    """pulls: list of (input_regex_or_empty, output_path)."""
    script = [{"type": "downloadFile", "file": zip_url, "output": "/" + zip_name,
               "message": "Downloading %s..." % zip_name}]
    for inp, out in pulls:
        script.append({"type": "extractFile", "file": "/" + zip_name,
                       "input": inp, "output": out, "message": "Extracting..."})
    script.append({"type": "deleteFile", "file": "/" + zip_name,
                   "message": "Cleaning up..."})
    return script


def zip_cia_option(zip_url, zip_name, inner, name):
    script = [{"type": "downloadFile", "file": zip_url, "output": "/" + zip_name,
               "message": "Downloading %s..." % zip_name},
              {"type": "extractFile", "file": "/" + zip_name, "input": inner,
               "output": "/" + name, "message": "Extracting..."},
              {"type": "installCia", "file": "/" + name,
               "message": "Installing %s..." % name},
              {"type": "deleteFile", "file": "/" + name, "message": "Cleaning up..."},
              {"type": "deleteFile", "file": "/" + zip_name, "message": "Cleaning up..."}]
    return script


def info(title, author, description, version, categories, icon, console=None,
         last_updated="", license_="", releasenotes=""):
    d = {
        "title": title,
        "author": author,
        "description": description[:270],
        "version": version,
        "category": categories,
        "console": console or ["3DS"],
        "icon_index": ICON_INDEX.get(icon, -1),
        "sheet_index": 0,
    }
    if last_updated:
        d["last_updated"] = last_updated
    if license_:
        d["license"] = license_
    if releasenotes:
        d["releasenotes"] = releasenotes
    return d


def lu(date):
    """'2024-06-18T00:21:50Z' -> UniStore date string format."""
    if not date:
        return ""
    try:
        dt = datetime.datetime.strptime(date[:19], "%Y-%m-%dT%H:%M:%S")
        return dt.strftime("%Y-%m-%d at %H:%M (UTC)")
    except ValueError:
        return date


GITHUB_ASSETS = []


def app(icon, title, author, description, version, last_updated, license_,
        released, options, categories=None, releasenotes="", console=None,
        extra=None):
    cats = categories or ["utility"]
    inf = info(title, author, description, version, cats, icon, console,
               lu(last_updated), license_, releasenotes or released)
    if extra:
        inf.update(extra)
    # collect URLs for check_urls.py
    for script in options.values():
        for a in script:
            if a.get("type") in ("downloadFile",):
                GITHUB_ASSETS.append(a["file"])
    e = {"info": inf}
    for name, script in options.items():
        e[name] = {"script": script}
    return e



def _load_github_apps():
    """Load the 74 GitHub-sourced app specs (tools/github_apps.json) and turn
    them into UniStore entries with verified release-download options."""
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        "github_apps.json")
    with open(path, encoding="utf8") as f:
        specs = json.load(f)

    out = []
    for spec in specs:
        options = {}
        for key, o in spec["options"].items():
            kind = o[0]
            if kind in ("cia", "3dsx"):
                options[key] = (cia_option(o[1], o[2]) if kind == "cia"
                                else three_dsx_option(o[1], o[2]))
            elif kind == "zipextract":
                options[key] = zip_extract_option(o[1], o[2], o[3])
            elif kind == "zipextract4":
                pulls = list(zip(o[3] if isinstance(o[3], list) else [o[3]],
                                 o[4] if isinstance(o[4], list) else [o[4]]))
                options[key] = zip_extract_option(o[1], "omni10.zip", pulls)
            elif kind in ("zipextract2", "zipextract3"):
                script = []
                outs = [x for x in o[3:] if isinstance(x, str)]
                urls = [x for x in o[1:3] if isinstance(x, str) and x.startswith("http")]
                for url, outp in zip(urls, outs):
                    script.append({"type": "downloadFile", "file": url,
                                   "output": outp, "message": "Downloading..."})
                options[key] = script
            else:
                raise ValueError("unknown kind %r for %s" % (kind, spec["repo"]))
        out.append(app(spec["icon"], spec["title"], spec["author"],
                       spec["desc"], spec["version"],
                       spec["last_updated"], "", "",
                       options, categories=spec["cats"],
                       extra={"github": "https://github.com/" + spec["repo"]}))
    return out


def build_apps():
    A = []
    ic = ICON_INDEX

    A.append(app("fbi", "FBI", "Steveice10",
        "Open source title manager for the 3DS. Install CIA files, manage "
        "titles and install homebrew from the SD card. This is the FBI-NH "
        "build recommended for 3DS homebrew setups.",
        "2.6.1", "2021-05-18T05:59:19Z", "mit", "Bug fixes and stability improvements",
        {
            "Download FBI.cia": cia_option(
                "https://github.com/nh-server/FBI-NH/releases/download/2.6.1/FBI.cia",
                "FBI.cia"),
            "Download FBI.3dsx": three_dsx_option(
                "https://github.com/nh-server/FBI-NH/releases/download/2.6.1/FBI.3dsx",
                "FBI.3dsx"),
        }, releasenotes="Latest FBI-NH release."))

    A.append(app("checkpoint", "Checkpoint", "Bernardo Giordano",
        "Fast and simple save manager for 3DS and DS games. Backs up and "
        "restores save data stored on your SD card.",
        "v5.3.0", "2026-10-13T19:22:44Z", "gpl-3.0",
        "Latest release with bug fixes.",
        {
            "Download Checkpoint.cia": cia_option(
                "https://github.com/BernardoGiordano/Checkpoint/releases/download/v5.3.0/Checkpoint.cia",
                "Checkpoint.cia"),
            "Download Checkpoint.3dsx": three_dsx_option(
                "https://github.com/BernardoGiordano/Checkpoint/releases/download/v5.3.0/Checkpoint.3dsx",
                "Checkpoint.3dsx"),
        }))

    A.append(app("hbl", "Homebrew Launcher", "fincs / devkitPro",
        "The official Homebrew Launcher for 3DS. This CIA installs a home menu "
        "alias that boots the Homebrew Launcher when launched.",
        "v1.0", "2018-07-26T21:33:37Z", "gpl-2.0", "",
        {
            "Download Homebrew_Launcher.cia": cia_option(
                "https://github.com/PabloMK7/homebrew_launcher_dummy/releases/download/v1.0/Homebrew_Launcher.cia",
                "Homebrew_Launcher.cia"),
        }))

    A.append(app("anemone3ds", "Anemone3DS", "astronautlevel2",
        "Theme, splash and badge manager for Ninjhax2/Boot9Strap based "
        "consoles. Browse and install themes from Theme Plaza.",
        "v3.0.1", "2024-06-18T00:21:50Z", "gpl-3.0",
        "Updated Theme Plaza support.",
        {
            "Download Anemone3DS.cia": cia_option(
                "https://github.com/astronautlevel2/Anemone3DS/releases/download/v3.0.1/Anemone3DS.cia",
                "Anemone3DS.cia"),
            "Download Anemone3DS.3dsx": three_dsx_option(
                "https://github.com/astronautlevel2/Anemone3DS/releases/download/v3.0.1/Anemone3DS.3dsx",
                "Anemone3DS.3dsx"),
        }))

    A.append(app("jksm", "JKSM", "J-D-K",
        "Advanced save manager for 3DS cartridge, digital and DS VC titles.",
        "05.08.2020", "2020-05-09T03:47:57Z", "gpl-3.0", "",
        {
            "Download JKSM.cia": cia_option(
                "https://github.com/J-D-K/JKSM/releases/download/05.08.2020/JKSM.cia",
                "JKSM.cia"),
            "Download JKSM.3dsx": three_dsx_option(
                "https://github.com/J-D-K/JKSM/releases/download/05.08.2020/JKSM.3dsx",
                "JKSM.3dsx"),
        }))

    A.append(app("lumaupdater", "Luma3DS Updater", "KunoichiZ / LumaTeam",
        "Updates Luma3DS custom firmware to the latest release from GitHub "
        "directly on your console.",
        "v2.6", "2021-11-05T00:00:00Z", "gpl-3.0", "",
        {
            "Download lumaupdater.cia": zip_cia_option(
                "https://github.com/KunoichiZ/lumaupdate/releases/download/v2.6/lumaupdater-2.6.zip",
                "lumaupdater-2.6.zip", "^lumaupdater.cia", "lumaupdater.cia"),
            "Download lumaupdater.3dsx": zip_extract_option(
                "https://github.com/KunoichiZ/lumaupdate/releases/download/v2.6/lumaupdater-2.6.zip",
                "lumaupdater-2.6.zip", [("^3ds", "/3ds")]),
        }))

    A.append(app("3dshell", "3DShell", "joel16",
        "Multi-purpose, open source file manager for the Nintendo 3DS with "
        "inode browsing, text editor and more.",
        "v5.1.0", "2021-03-23T19:28:05Z", "gpl-3.0", "",
        {
            "Download 3DShell.cia": cia_option(
                "https://github.com/joel16/3DShell/releases/download/v5.1.0/3DShell.cia",
                "3DShell.cia"),
            "Download 3DShell.3dsx": three_dsx_option(
                "https://github.com/joel16/3DShell/releases/download/v5.1.0/3DShell.3dsx",
                "3DShell.3dsx"),
        }))

    A.append(app("godmode9", "GodMode9", "d0k3",
        "Full access file browser for the 3DS console. A Swiss army knife for "
        "NAND operations, dumping and file management. Requires custom firmware.",
        "v2.2.3", "2026-03-31T13:36:06Z", "gpl-3.0",
        "Latest GodMode9 release. The FIRM is installed to /luma/payloads so "
        "you can open it with the (right shoulder) chainloader in Luma3DS.",
        {
            "Download GodMode9.firm": zip_extract_option(
                "https://github.com/d0k3/GodMode9/releases/download/v2.2.3/GodMode9-v2.2.3-20260331144941.zip",
                "GodMode9.zip", [
                    (r"^GodMode9.firm$", "/luma/payloads/GodMode9.firm"),
                    (r"^gm9", "/gm9"),
                ]),
        }, categories=["utility", "cfw"]))

    A.append(app("retroarch", "RetroArch", "libretro",
        "Cross-platform, sophisticated frontend for the libretro API with "
        "hundreds of game and emulator cores. A full bundle with assets and "
        "cores, ready to run.",
        "v1.21.0", "2025-04-28T10:49:00Z", "gpl-3.0",
        "Core downloads for a large number of systems come built-in; individual "
        "cores can also be sideloaded into the cores folder.",
        {
            "Download RetroArch.cia": zip_cia_option(
                "https://buildbot.libretro.com/stable/1.21.0/nintendo/3ds/RetroArch_cia.7z",
                "RetroArch_cia.7z", r"^retroarch_cia/cia/retroarch_3ds.cia",
                "retroarch_3ds.cia"),
            "Download RetroArch.3dsx": zip_extract_option(
                "https://buildbot.libretro.com/stable/1.21.0/nintendo/3ds/RetroArch_3dsx.7z",
                "RetroArch_3dsx.7z", [(r"^retroarch_3dsx/3dsx/3ds", "/3ds")]),
        }, categories=["emulator"]))

    A.append(app("ctrmus", "ctrmus", "deltabeard / Mahyar Koshkouei",
        "Lightweight music player for the 3DS supporting FLAC, Vorbis, MP3 "
        "and more formats.",
        "v0.5.3", "2025-10-18T09:13:25Z", "gpl-3.0", "",
        {
            "Download ctrmus.cia": cia_option(
                "https://github.com/deltabeard/ctrmus/releases/download/v0.5.3/ctrmus.cia",
                "ctrmus.cia"),
            "Download ctrmus.3dsx": three_dsx_option(
                "https://github.com/deltabeard/ctrmus/releases/download/v0.5.3/ctrmus.3dsx",
                "ctrmus.3dsx"),
        }, categories=["media", "utility"]))

    A.append(app("mgba", "mGBA", "endrift",
        "Fast and accurate Game Boy Advance emulator, also supports Game Boy "
        "and Game Boy Color.",
        "0.10.5", "2025-03-09T03:59:39Z", "mpl-2.0", "",
        {
            "Download mgba.3dsx": zip_extract_option(
                "https://github.com/mgba-emu/mgba/releases/download/0.10.5/mGBA-0.10.5-3ds.7z",
                "mGBA-0.10.5-3ds.7z", [
                    (r"^mGBA-.*-3ds.*/3dsx/mgba.3dsx", "%3DSX%/mgba.3dsx"),
                ]),
            "Download mgba.cia": zip_cia_option(
                "https://github.com/mgba-emu/mgba/releases/download/0.10.5/mGBA-0.10.5-3ds.7z",
                "mGBA-0.10.5-3ds.7z", r"^mGBA-.*-3ds.*/cia/mgba.cia", "mgba.cia"),
        }, categories=["emulator"]))

    A.append(app("twilightmenu", "TWiLight Menu++", "Rocket Robz / DS-Homebrew",
        "Custom DSi style menu providing DS games on 3DS, custom themes, and "
        "emulator integration. Installs NTM, boot files and the 3DS CIA.",
        "v27.25.1", "2026-10-13T02:28:25Z", "gpl-3.0",
        "Latest release of TWiLight Menu++.",
        {
            "Download TWiLight Menu++": [
                {"type": "downloadRelease", "repo": "DS-Homebrew/TWiLightMenu",
                 "file": "TWiLightMenu-3DS.7z", "output": "/TWiLightMenu-3DS.7z",
                 "message": "Downloading TWiLight Menu++..."},
                {"type": "extractFile", "file": "/TWiLightMenu-3DS.7z",
                 "input": "^_nds", "output": "/_nds", "message": "Extracting..."},
                {"type": "extractFile", "file": "/TWiLightMenu-3DS.7z",
                 "input": "^BOOT.NDS", "output": "/BOOT.NDS",
                 "message": "Extracting..."},
                {"type": "extractFile", "file": "/TWiLightMenu-3DS.7z",
                 "input": "^TWiLight Menu.cia", "output": "/TWiLight Menu.cia",
                 "message": "Extracting..."},
                {"type": "installCia", "file": "/TWiLight Menu.cia",
                 "message": "Installing TWiLight Menu++..."},
                {"type": "deleteFile", "file": "/TWiLight Menu.cia",
                 "message": "Cleaning up..."},
                {"type": "deleteFile", "file": "/TWiLightMenu-3DS.7z",
                 "message": "Cleaning up..."},
            ],
        }, categories=["emulator", "utility"]))

    A.append(app("univup", "Universal-Updater", "Universal-Team",
        "The app you are using right now: an easy to use store for 3DS and DS "
        "homebrew. Keep it up to date!",
        "v3.4.1", "2026-06-20T17:08:42Z", "gpl-3.0", "",
        {
            "Download Universal-Updater.cia": cia_option(
                "https://github.com/Universal-Team/Universal-Updater/releases/download/v3.4.1/Universal-Updater.cia",
                "Universal-Updater.cia"),
            "Download Universal-Updater.3dsx": three_dsx_option(
                "https://github.com/Universal-Team/Universal-Updater/releases/download/v3.4.1/Universal-Updater.3dsx",
                "Universal-Updater.3dsx"),
        }))

    A.append(app("ftpd", "FTPD", "mtheall",
        "FTP server for the 3DS. Copy files to and from your SD card wirelessly.",
        "v3.2.1", "2024-11-17T07:29:51Z", "gpl-3.0", "",
        {
            "Download ftpd.cia": cia_option(
                "https://github.com/mtheall/ftpd/releases/download/v3.2.1/ftpd.cia",
                "ftpd.cia"),
            "Download ftpd.3dsx": three_dsx_option(
                "https://github.com/mtheall/ftpd/releases/download/v3.2.1/ftpd.3dsx",
                "ftpd.3dsx"),
        }))

    A.append(app("gytb", "GYTB", "MrCheeze / MechanicalDragon0687",
        "Create and install custom badges for the 3DS HOME menu from the "
        "badges folder on your SD card.",
        "1.0", "2019-02-02T20:53:45Z", "mit", "",
        {
            "Download GYTB.cia": cia_option(
                "https://github.com/MechanicalDragon0687/GYTB/releases/download/1.0/GYTB.cia",
                "GYTB.cia"),
            "Download GYTB.3dsx": zip_extract_option(
                "https://github.com/MechanicalDragon0687/GYTB/releases/download/1.0/GYTB_hax.zip",
                "GYTB_hax.zip", [(r"^3ds", "/3ds")]),
        }, categories=["customization", "utility"]))

    A.append(app("3dscontroller", "3DSController", "CTurt",
        "Use your 3DS as a wireless game controller for your PC.",
        "0.6", "2015-09-08T22:08:00Z", "mit", "",
        {
            "Download 3DSController.3dsx": zip_extract_option(
                "https://github.com/CTurt/3DSController/releases/download/0.6/3DSController0.6.zip",
                "3DSController0.6.zip", [
                    (r"^3DS/3DSController.3dsx", "%3DSX%/3DSController.3dsx"),
                    (r"^PC", "/3ds/3DSController-PC"),
                ]),
            "Download 3DSController.cia": zip_cia_option(
                "https://github.com/CTurt/3DSController/releases/download/0.6/3DSController0.6.zip",
                "3DSController0.6.zip", r"^3DS/3DSController.cia", "3DSController.cia"),
        }))

    A.append(app("cthulhu", "Cthulhu", "Ryuzaki-MrL",
        "Manage play time and step history recorded on your 3DS.",
        "1.3.5", "2019-11-28T09:08:38Z", "gpl-3.0", "",
        {
            "Download Cthulhu.3dsx": three_dsx_option(
                "https://github.com/Ryuzaki-MrL/Cthulhu/releases/download/1.3.5/Cthulhu.3dsx",
                "Cthulhu.3dsx"),
        }))

    A.append(app("dsp1", "DSP1", "zoogie",
        "Dumps the DSP firmware to /3ds so homebrew apps can play audio. Run "
        "this once after installing CFW if homebrew sound is not working.",
        "v1.0", "2017-05-03T01:57:36Z", "mit", "",
        {
            "Download DSP1.cia": cia_option(
                "https://github.com/zoogie/DSP1/releases/download/v1.0/DSP1.cia",
                "DSP1.cia"),
            "Download DSP1.3dsx": three_dsx_option(
                "https://github.com/zoogie/DSP1/releases/download/v1.0/DSP1.3dsx",
                "DSP1.3dsx"),
        }))

    A.append(app("nimbus", "Pretendo (Nimbus)", "Pretendo Network",
        "Nexus replacement patches that let you play online on the pretendo "
        "network instead of Nintendo Network. Installs the Nimbus CIA and updater.",
        "v2.2.0", "2026-10-04T18:18:03Z", "gpl-3.0",
        "Latest Nimbus release for Pretendo Network.",
        {
            "Download nimbus.cia": zip_cia_option(
                "https://github.com/PretendoNetwork/nimbus/releases/download/v2.2.0/cia.2.2.0.zip",
                "cia.2.2.0.zip", r"^cias/nimbus.cia", "nimbus.cia"),
            "Download nimbus.3dsx": zip_extract_option(
                "https://github.com/PretendoNetwork/nimbus/releases/download/v2.2.0/3dsx.2.2.0.zip",
                "3dsx.2.2.0.zip", [(r"^3ds", "/3ds")]),
        }, extra={"preinstall_message":
                  "Requires a Pretendo Network account and custom firmware."}))

    A.append(app("snes9x", "Snes9x for 3DS", "bubble2k16",
        "Super Nintendo (SNES/Super Famicom) emulator with good performance "
        "on old 3DS models.",
        "v1.30", "2018-03-24T01:43:21Z", "snes9x license (non-commercial)",
        "",
        {
            "Download snes9x_3ds.cia": zip_cia_option(
                "https://github.com/bubble2k16/snes9x_3ds/releases/download/v1.30/snes9x_3ds-v1.30.zip",
                "snes9x_3ds-v1.30.zip", r"^snes9x_3ds.cia", "snes9x_3ds.cia"),
            "Download snes9x_3ds.3dsx": zip_extract_option(
                "https://github.com/bubble2k16/snes9x_3ds/releases/download/v1.30/snes9x_3ds-v1.30.zip",
                "snes9x_3ds-v1.30.zip", [
                    (r"^snes9x_3ds.3dsx", "%3DSX%/snes9x_3ds.3dsx"),
                    (r"^snes9x_3ds.smdh", "%3DSX%/snes9x_3ds.smdh"),
                    (r"^snes9x_3ds_top.png", "%3DSX%/snes9x_3ds_top.png"),
                ]),
        }, categories=["emulator"]))

    A.append(app("picodrive", "PicoDrive for 3DS", "bubble2k16",
        "Sega Genesis / Mega Drive, Sega Master System and Game Gear emulator "
        "optimized for the 3DS.",
        "v0.94", "2018-03-24T02:19:48Z", "non-commercial license", "",
        {
            "Download picodrive_3ds.cia": zip_cia_option(
                "https://github.com/bubble2k16/picodrive_3ds/releases/download/v0.94/picodrive_3ds-v0.94.zip",
                "picodrive_3ds-v0.94.zip", r"^picodrive_3ds.cia", "picodrive_3ds.cia"),
            "Download picodrive_3ds.3dsx": zip_extract_option(
                "https://github.com/bubble2k16/picodrive_3ds/releases/download/v0.94/picodrive_3ds-v0.94.zip",
                "picodrive_3ds-v0.94.zip", [
                    (r"^picodrive_3ds.3dsx", "%3DSX%/picodrive_3ds.3dsx"),
                    (r"^picodrive_3ds.smdh", "%3DSX%/picodrive_3ds.smdh"),
                    (r"^picodrive_3ds_top.png", "%3DSX%/picodrive_3ds_top.png"),
                ]),
        }, categories=["emulator"]))

    A.append(app("daedalusx64", "DaedalusX64-3DS", "MasterFeizz",
        "Nintendo 64 emulator for the 3DS, ported from the PSP.",
        "v1.0", "2022-10-16T21:47:42Z", "gpl-2.0", "",
        {
            "Download DaedalusX64.cia": cia_option(
                "https://github.com/masterfeizz/DaedalusX64-3DS/releases/download/v1.0/DaedalusX64.cia",
                "DaedalusX64.cia"),
            "Download DaedalusX64.3dsx": three_dsx_option(
                "https://github.com/masterfeizz/DaedalusX64-3DS/releases/download/v1.0/DaedalusX64.3dsx",
                "DaedalusX64.3dsx"),
        }, categories=["emulator"], extra={"preinstall_message":
            "Best running on New 3DS. Old 3DS support is limited."}))

    A.append(app("videoplayer", "Video Player for 3DS", "Core 2 Extreme",
        "Play MP4/H.264 videos on your 3DS from the SD card.",
        "v1.8.0", "2026-09-11T14:48:44Z", "gpl-3.0", "",
        {
            "Download Video_player_for_3DS.cia": cia_option(
                "https://github.com/Core-2-Extreme/Video_player_for_3DS/releases/download/v1.8.0/Video_player_for_3DS.cia",
                "Video_player_for_3DS.cia"),
            "Download Video_player_for_3DS.3dsx": three_dsx_option(
                "https://github.com/Core-2-Extreme/Video_player_for_3DS/releases/download/v1.8.0/Video_player_for_3DS.3dsx",
                "Video_player_for_3DS.3dsx"),
            "[Old3DS] Video_player_for_3DS_high_ram.cia": cia_option(
                "https://github.com/Core-2-Extreme/Video_player_for_3DS/releases/download/v1.8.0/Video_player_for_3DS_high_ram.cia",
                "Video_player_for_3DS_high_ram.cia"),
        }, categories=["media", "app"]))

    A.append(app("notepad3ds", "Notepad3DS", "Maeve",
        "Simple and handy .txt editor for the 3DS.",
        "1.1.2", "2017-12-06T15:58:06Z", "mit", "",
        {
            "Download Notepad3DS.cia": cia_option(
                "https://github.com/MaeveMcT/Notepad3DS/releases/download/1.1.2/Notepad3DS.cia",
                "Notepad3DS.cia"),
            "Download Notepad3DS.3dsx": three_dsx_option(
                "https://github.com/MaeveMcT/Notepad3DS/releases/download/1.1.2/Notepad3DS.3dsx",
                "Notepad3DS.3dsx"),
        }, categories=["utility", "app"]))

    A.append(app("3dsident", "3DSident", "joel16",
        "Display detailed system information: battery, firmware, hardware, "
        "memory and more.",
        "0.94", "2026-03-25T12:39:41Z", "zlib", "",
        {
            "Download 3dsident.cia": cia_option(
                "https://github.com/joel16/3DSident/releases/download/0.94/3DSident.cia",
                "3DSident.cia"),
            "Download 3dsident.3dsx": three_dsx_option(
                "https://github.com/joel16/3DSident/releases/download/0.94/3DSident.3dsx",
                "3DSident.3dsx"),
        }))

    A.append(app("fastplaycoin", "FastPlayCoin", "CorySanin / MrCheeze",
        "Modify your Play Coin count without step counting.",
        "v1.0", "2017-11-11T09:44:57Z", "gpl-2.0", "",
        {
            "Download FastPlayCoin.cia": cia_option(
                "https://github.com/CorySanin/FastPlayCoin/releases/download/v1.0/FastPlayCoin.cia",
                "FastPlayCoin.cia"),
            "Download FastPlayCoin.3dsx": three_dsx_option(
                "https://github.com/CorySanin/FastPlayCoin/releases/download/v1.0/FastPlayCoin.3dsx",
                "FastPlayCoin.3dsx"),
        }))

    A.append(app("recovery", "Recovery Tool 3DS", "joel16",
        "Backup and restore NAND data using SQLite .sav backups.",
        "v1.40", "2018-02-18T01:09:31Z", "mit", "",
        {
            "Download 3DS_Recovery_Tool.cia": cia_option(
                "https://github.com/joel16/3DS-Recovery-Tool/releases/download/v1.40/3DS_Recovery_Tool.cia",
                "3DS_Recovery_Tool.cia"),
            "Download 3DS_Recovery_Tool.3dsx": three_dsx_option(
                "https://github.com/joel16/3DS-Recovery-Tool/releases/download/v1.40/3DS_Recovery_Tool.3dsx",
                "3DS_Recovery_Tool.3dsx"),
        }))

    A.append(app("bootntr", "BootNTR Selector", "Nanquitas",
        "Launch NTR CFW for plugin support (cheat plugins, custom firmware "
        "extensions) on your 3DS.",
        "v2.13.7", "2022-08-30T10:45:54Z", "mit", "",
        {
            "Download BootNTRSelector.3dsx": three_dsx_option(
                "https://github.com/Nanquitas/BootNTR/releases/download/v2.13.7/BootNTRSelector.3dsx",
                "BootNTRSelector.3dsx"),
        }))

    A.append(app("tiksweep", "tikSweep", "DanTheMan827",
        "Remove unused or duplicate tickets from your console's ticket database.",
        "v1.1.2", "2017-01-07T03:05:51Z", "gpl-3.0", "",
        {
            "Download tikSweep.cia": cia_option(
                "https://github.com/DanTheMan827/tikSweep/releases/download/v1.1.2/tikSweep.cia",
                "tikSweep.cia"),
            "Download tikSweep.3dsx": zip_extract_option(
                "https://github.com/DanTheMan827/tikSweep/releases/download/v1.1.2/tikSweep.zip",
                "tikSweep.zip", [(r"^3ds-arm/3ds", "/3ds")]),
        }))

    A.append(app("updatesuppressor", "UpdateSuppressor", "GiantBlargg",
        "Removes the system update nag icon so your 3DS stops asking to "
        "update.",
        "v0.2.0", "2016-01-21T08:10:53Z", "mit", "",
        {
            "Download UpdateSuppressor.cia": cia_option(
                "https://github.com/GiantBlargg/UpdateSuppressor/releases/download/v0.2.0/UpdateSuppressor.cia",
                "UpdateSuppressor.cia"),
            "Download UpdateSuppressor.3dsx": zip_extract_option(
                "https://github.com/GiantBlargg/UpdateSuppressor/releases/download/v0.2.0/UpdateSuppressor-3dsx.zip",
                "UpdateSuppressor-3dsx.zip", [
                    (r"^UpdateSuppressor/UpdateSuppressor.3dsx", "%3DSX%/UpdateSuppressor.3dsx"),
                    (r"^UpdateSuppressor/UpdateSuppressor.smdh", "%3DSX%/UpdateSuppressor.smdh"),
                ]),
        }))

    A.append(app("notifymii", "NotifyMii", "Ryuzaki-MrL",
        "Manage and delete notification data on your 3DS console.",
        "1.2", "2016-05-24T15:23:21Z", "gpl-3.0", "",
        {
            "Download NotifyMii.cia": cia_option(
                "https://github.com/Ryuzaki-MrL/NotifyMii/releases/download/1.2/NotifyMii.cia",
                "NotifyMii.cia"),
            "Download NotifyMii.3dsx": zip_extract_option(
                "https://github.com/Ryuzaki-MrL/NotifyMii/releases/download/1.2/NotifyMii.zip",
                "NotifyMii.zip", [(r"^3ds/NotifyMii", "/3ds/NotifyMii")]),
        }))

    A.append(app("quickreboot", "Quick Reboot", "Asellus / AlbertoSONIC",
        "Quickly reboot the console without closing your current homebrew.",
        "v1.0.1", "2016-05-18T11:55:39Z", "mit", "",
        {
            "Download 3DSQuickReboot.cia": zip_cia_option(
                "https://github.com/Asellus/3DS_Quick_Reboot/releases/download/v1.0.1/3DSQuickReboot-v1.0.1.zip",
                "3DSQuickReboot-v1.0.1.zip", r"^3DSQuickReboot.cia", "3DSQuickReboot.cia"),
            "Download 3DSQuickReboot.3dsx": zip_extract_option(
                "https://github.com/Asellus/3DS_Quick_Reboot/releases/download/v1.0.1/3DSQuickReboot-v1.0.1.zip",
                "3DSQuickReboot-v1.0.1.zip", [
                    (r"^3ds/3DSQuickReboot/(3DSQuickReboot\.3dsx)", "%3DSX%/3DSQuickReboot.3dsx"),
                    (r"^3ds/3DSQuickReboot/(3DSQuickReboot\.smdh)", "%3DSX%/3DSQuickReboot.smdh"),
                ]),
        }))

    A.append(app("gameyob", "GameYob", "Drenn / SombrAbsol",
        "Game Boy and Game Boy Color emulator.",
        "1.0.8", "2021-10-09T18:40:44Z", "mit", "",
        {
            "Download GameYob.cia": cia_option(
                "https://github.com/SombrAbsol/GameYob-3DS/releases/download/1.0.8/GameYob.cia",
                "GameYob.cia"),
            "Download GameYob.3dsx": three_dsx_option(
                "https://github.com/SombrAbsol/GameYob-3DS/releases/download/1.0.8/GameYob.3dsx",
                "GameYob.3dsx"),
        }, categories=["emulator"]))

    A.append(app("limeplayer", "LimePlayer3DS", "oreo639",
        "Lightweight music player supporting a wide range of formats.",
        "v0.0.10", "2021-05-15T07:58:46Z", "gpl-3.0", "",
        {
            "Download LimePlayer3DS.3dsx": three_dsx_option(
                "https://github.com/oreo639/LimePlayer3DS/releases/download/v0.0.10/LimePlayer3DS.3dsx",
                "LimePlayer3DS.3dsx"),
        }, categories=["media", "app"]))

    A.append(app("fourthtube", "FourthTube", "erievs / Core 2 Extreme",
        "Watch YouTube videos on your 3DS using a client built for the "
        "console. Requires network access and battery life.",
        "b34.1", "2026-02-06T02:00:50Z", "gpl-3.0",
        "Latest FourthTube build.",
        {
            "Download FourthTube.cia": cia_option(
                "https://github.com/erievs/FourthTube/releases/download/b34.1/FourthTube.cia",
                "FourthTube.cia"),
            "Download FourthTube.3dsx": three_dsx_option(
                "https://github.com/erievs/FourthTube/releases/download/b34.1/FourthTube.3dsx",
                "FourthTube.3dsx"),
        }, categories=["media", "app"]))

    A.append(app("vice3ds", "vice3DS", "badda71",
        "Commodore 64 emulator based on VICE, with REU and joystick support.",
        "2.4.2", "2023-02-11T20:33:51Z", "gpl-2.0 (VICE)", "",
        {
            "Download vice3DS-C64.cia": cia_option(
                "https://github.com/badda71/vice3ds/releases/download/2.4.2/vice3DS-C64.cia",
                "vice3DS-C64.cia"),
            "Download vice3DS-C64.3dsx": three_dsx_option(
                "https://github.com/badda71/vice3ds/releases/download/2.4.2/vice3DS-C64.3dsx",
                "vice3DS-C64.3dsx"),
        }, categories=["emulator"]))

    A.append(app("pomegranate", "Pomegranate", "sheepy0125",
        "Modern homebrew app browser with a colorful interface.",
        "v1.1.5", "2026-02-14T04:01:11Z", "mit", "",
        {
            "Download Pomegranate.cia": cia_option(
                "https://github.com/sheepy0125/pomegranate/releases/download/v1.1.5/Pomegranate.cia",
                "Pomegranate.cia"),
            "Download pomegranate.3dsx": three_dsx_option(
                "https://github.com/sheepy0125/pomegranate/releases/download/v1.1.5/pomegranate.3dsx",
                "pomegranate.3dsx"),
        }, categories=["utility", "app"]))

    A.append(app("level256", "Level256 Installer", "Tekito-256",
        "A small CFW helper that installs packs to Level256.",
        "v2.0.0", "2026-10-17T12:09:29Z", "Freeware", "",
        {
            "Download Level256Installer.cia": cia_option(
                "https://github.com/Tekito-256/level256-installer/releases/download/v2.0.0/Level256Installer.cia",
                "Level256Installer.cia"),
        }, categories=["utility", "cfw"]))

    A.append(app("satellazone", "SatellaZone", "MegaPika",
        "StreetPass Zone alternative: lets you send StreetPass data without a "
        "relay zone. Region-specific installs write to /luma/titles.",
        "2.2.1", "2024-05-01T15:19:30Z", "gpl-3.0",
        "Requires Luma3DS game patching enabled.",
        {
            "Install (USA)": [
                {"type": "rmdir", "directory": "/luma/titles/0004001000021B00/romfs",
                 "message": "Removing old SatellaZone data..."},
                {"type": "downloadFile",
                 "file": "https://github.com/Aftendo/SatellaZone/releases/download/2.2.1/SatellaZone.zip",
                 "output": "/SatellaZone.zip",
                 "message": "Downloading SatellaZone.zip..."},
                {"type": "extractFile", "file": "/SatellaZone.zip", "input": "",
                 "output": "/luma/titles/0004001000021B00/",
                 "message": "Extracting..."},
                {"type": "deleteFile", "file": "/SatellaZone.zip",
                 "message": "Cleaning up..."},
            ],
            "Install (EUR)": [
                {"type": "rmdir", "directory": "/luma/titles/0004001000022B00/romfs",
                 "message": "Removing old SatellaZone data..."},
                {"type": "downloadFile",
                 "file": "https://github.com/Aftendo/SatellaZone/releases/download/2.2.1/SatellaZone.zip",
                 "output": "/SatellaZone.zip",
                 "message": "Downloading SatellaZone.zip..."},
                {"type": "extractFile", "file": "/SatellaZone.zip", "input": "",
                 "output": "/luma/titles/0004001000022B00/",
                 "message": "Extracting..."},
                {"type": "deleteFile", "file": "/SatellaZone.zip",
                 "message": "Cleaning up..."},
            ],
        }, extra={"preinstall_message":
            "Requires Luma3DS 'Enable game patching' selected in the "
            "Luma configuration menu."}))

    A.append(app("storefront", "3DS Storefront", "Drake-Rochelle",
        "Alternative homebrew storefront with HTML-style browsing of 3DS "
        "homebrew and freeware.",
        "V0.6", "2020-05-15T00:00:00Z", "mit", "",
        {
            "Download 3DS-Storefront.3dsx": three_dsx_option(
                "https://github.com/Drake-Rochelle/3DS-Storefront/releases/download/V0.6/3DS-Storefront.3dsx",
                "3DS-Storefront.3dsx"),
        }, categories=["app", "utility"]))

    A.append(app("thenaya", "Thenaya", "HiddenRamblings",
        "Amiibo cloning and backup tool for the 3DS.",
        "v0.8.3", "2025-10-18T00:00:00Z", "mit", "",
        {
            "Download Thenaya.cia": cia_option(
                "https://github.com/HiddenRamblings/Thenaya/releases/download/latest/Thenaya.cia",
                "Thenaya.cia"),
            "Download Thenaya.3dsx": zip_extract_option(
                "https://github.com/HiddenRamblings/Thenaya/releases/download/latest/Thenaya_v0.8.3.zip",
                "Thenaya_v0.8.3.zip", [(r"^3ds/Thenaya", "/3ds/Thenaya")]),
        }))

    A.append(app("fbireloaded", "FBI Reloaded", "TheRealZora",
        "Enhanced FBI fork with extra features: theme tweaks and more.",
        "2.6.1", "2025-11-02T00:00:00Z", "mit", "",
        {
            "Download FBI Reloaded (light).cia": cia_option(
                "https://github.com/TheRealZora/FBI-Reloaded/releases/download/2.6.1/FBI-Reloaded_light.cia",
                "FBI-Reloaded_light.cia"),
            "Download FBI Reloaded (light).3dsx": three_dsx_option(
                "https://github.com/TheRealZora/FBI-Reloaded/releases/download/2.6.1/FBI-Reloaded_light.3dsx",
                "FBI-Reloaded_light.3dsx"),
            "Download FBI Reloaded (dark).cia": cia_option(
                "https://github.com/TheRealZora/FBI-Reloaded/releases/download/2.6.1/FBI-Reloaded_dark.cia",
                "FBI-Reloaded_dark.cia"),
            "Download FBI Reloaded (dark).3dsx": three_dsx_option(
                "https://github.com/TheRealZora/FBI-Reloaded/releases/download/2.6.1/FBI-Reloaded_dark.3dsx",
                "FBI-Reloaded_dark.3dsx"),
        }))

    A.append(app("tinyformat", "TinyFormat", "javimadgit",
        "Quickly format system memory without going through system settings.",
        "v1.0.0", "2018-06-01T00:00:00Z", "gpl-3.0", "",
        {
            "Download TinyFormat.cia": zip_cia_option(
                "https://github.com/javimadgit/TinyFormat/releases/download/v1.0.0/TinyFormat_v1.0.0.zip",
                "TinyFormat_v1.0.0.zip", r"^TinyFormat\.cia$", "TinyFormat.cia"),
            "Download TinyFormat.3dsx": zip_extract_option(
                "https://github.com/javimadgit/TinyFormat/releases/download/v1.0.0/TinyFormat_v1.0.0.zip",
                "TinyFormat_v1.0.0.zip", [
                    (r"^3ds/TinyFormat/(TinyFormat\.3dsx)", "%3DSX%/TinyFormat.3dsx"),
                    (r"^3ds/TinyFormat/(TinyFormat\.smdh)", "%3DSX%/TinyFormat.smdh"),
                ]),
        }, extra={"preinstall_message":
            "WARNING: This formats system memory; back up your SD card and "
            "data first."}))

    A.append(app("tikdevil", "TIKdevil", "Kyraminol",
        "Batch installer for title tickets from a /tikdevil folder on your "
        "SD card.",
        "v0.2", "2025-11-28T00:00:00Z", "gpl-3.0", "",
        {
            "Download TIKdevil.cia": cia_option(
                "https://github.com/Kyraminol/TIKdevil/releases/download/v0.2/TIKdevil.cia",
                "TIKdevil.cia"),
            "Download TIKdevil.3dsx": zip_extract_option(
                "https://github.com/Kyraminol/TIKdevil/releases/download/v0.2/TIKdevil.zip",
                "TIKdevil.zip", [(r"^3ds/TIKdevil", "/3ds/TIKdevil")]),
        }))

    A.append(app("firmmux", "FirmMux", "nextcode4u",
        "Multi-system emulator bundle installer that fills the SD card with "
        "rom folders and firmwares for FCEUX, PicoDrive, and more.",
        "v1.0.4-beta8", "2024-04-20T00:00:00Z", "gpl-3.0", "",
        {
            "Download FirmMux-SD.zip": zip_extract_option(
                "https://github.com/nextcode4u/FirmMux/releases/download/v1.0.4-beta8/FirmMux-SD.zip",
                "FirmMux-SD.zip", [("", "/")]),
        }, categories=["emulator", "utility"], extra={"preinstall_message":
            "Downloads a full SD-card bundle; only run this on a fresh SD "
            "card."}))

    A.append(app("3hs", "hShop (3hs)", "hShop Team / erista",
        "Browse and install homebrew directly from the hShop servers. "
        "Requires CFW. The downloads below are provided by hShop.",
        "latest", "2024-11-22T00:00:00Z", "gpl-3.0", "",
        {
            "Download 3hs.cia": cia_option(
                "https://download2.erista.me/3hs/3hs.cia", "3hs.cia"),
            "Download 3hs.3dsx": three_dsx_option(
                "https://download2.erista.me/3hs/3hs.3dsx", "3hs.3dsx"),
        }, extra={"wiki": "https://hshop.erista.me/3hs"}))

    A.extend(_load_github_apps())

    return A


# ---------------------------------------------------------------------------
# T3X generation (tex3ds compatible: atlas / rgba8888 / no compression)
# ---------------------------------------------------------------------------

def build_t3x(dest):
    try:
        from PIL import Image
    except ImportError:
        print("Pillow required for the icon sheet:  pip install pillow")
        return False
    icons_dir = os.path.join(ROOT, "icons", "icons")
    # NOTE: ICONS order must match ICON_INDEX; assert below
    ICON_PX = 48
    # power of two atlas: 512 fits 10x10 = 100 icons; 1024 fits 120
    ATLAS = 512 if len(ICONS) <= (512 // ICON_PX) ** 2 else 1024
    COLS = ATLAS // ICON_PX
    assert len(ICONS) <= COLS * COLS, "icon sheet overflow"

    atlas = Image.new("RGBA", (ATLAS, ATLAS), (0, 0, 0, 0))
    subs = []
    for i, name in enumerate(ICONS):
        path = os.path.join(icons_dir, name + ".png")
        if not os.path.isfile(path):
            print("Missing icon: %s" % path)
            return False
        im = Image.open(path).convert("RGBA")
        if im.size != (ICON_PX, ICON_PX):
            im = im.resize((ICON_PX, ICON_PX), Image.LANCZOS)
        x, y = (i % COLS) * ICON_PX, (i // COLS) * ICON_PX
        atlas.paste(im, (x, y))
        # tex3ds UV order: top = 1 - y/H (v of the sub's first pixel row),
        # bottom = 1 - (y+h)/H (v axis runs bottom-up on the PICA)
        subs.append((x / ATLAS, 1.0 - y / ATLAS,
                     (x + ICON_PX) / ATLAS, 1.0 - (y + ICON_PX) / ATLAS))

    # PICA Morton swizzle per 8x8 tile
    def morton(x, y):
        m = 0
        for b in range(3):
            m |= ((x >> b) & 1) << (2 * b)
            m |= ((y >> b) & 1) << (2 * b + 1)
        return m

    px = atlas.load()
    raw = bytearray()
    for ty in range(ATLAS // 8):
        for tx in range(ATLAS // 8):
            tile = [(0, 0, 0, 0)] * 64
            for j in range(8):
                for i in range(8):
                    r, g, b, a = px[tx * 8 + i, ty * 8 + j]
                    tile[j * 8 + i] = (r, g, b, a)
            # stream slot i holds the pixel whose Morton index equals i
            pos=[None]*64
            for yy in range(8):
                for xx in range(8):
                    pos[morton(xx,yy)] = tile[yy*8+xx]
            for r,g,b,a in pos:
                raw += bytes((a, b, g, r)) # ABGR byte order

    # compression header: none
    payload = bytearray()
    payload.append(0x00)
    payload += bytes((len(raw) & 0xff, (len(raw) >> 8) & 0xff, (len(raw) >> 16) & 0xff))
    payload += raw
    while len(payload) % 4:
        payload.append(0)

    out = bytearray()
    out += struct.pack("<HBBB", len(subs),
                       ((int(math.log2(ATLAS)) - 3)) |
                       ((int(math.log2(ATLAS)) - 3) << 3),
                       0x00, 0)  # count, params, RGBA8888, mipmaps 0
    for left, top, right, bottom in subs:
        out += struct.pack("<HH", ICON_PX, ICON_PX)
        for v in (left, top, right, bottom):
            out += struct.pack("<H", min(65535, max(0, int(round(v * 1024)))))
    out += payload

    with open(dest, "wb") as f:
        f.write(out)
    print("Wrote %s (%d bytes, %d icons)" % (dest, len(out), len(subs)))
    return True


# ---------------------------------------------------------------------------

def main():
    apps_only = "--apps-only" in sys.argv
    apps = build_apps()

    store = {
        "storeInfo": {
            "title": "Pinky's Custom Store",
            "author": "pinkythegawd (MikePinku)",
            "description": "A curated Universal Updater store with working "
                           "homebrew downloads for Nintendo 3DS/2DS: utilities, "
                           "emulators, media and CFW tools.",
            "file": "pinky-store.unistore",
            "url": STORE_URL,
            "infoURL": RAW + "/unistore/pinky-store-info.json",
            "sheet": "pinky-store.t3x",
            "sheetURL": SHEET_URL,
            "bg_index": 0,
            "bg_sheet": 0,
            "version": 3,
            "revision": REVISION,
        },
        "storeContent": apps,
    }

    uni = os.path.join(ROOT, "unistore", "pinky-store.unistore")
    os.makedirs(os.path.dirname(uni), exist_ok=True)
    with open(uni, "w", encoding="utf8") as f:
        json.dump(store, f, ensure_ascii=False, indent=1)
        f.write("\n")
    print("Wrote %s (%d apps)" % (uni, len(apps)))

    with open(os.path.join(ROOT, "unistore", "pinky-store-info.json"), "w",
              encoding="utf8") as f:
        json.dump(store["storeInfo"], f, ensure_ascii=False, indent=1)
        f.write("\n")
    print("Wrote pinky-store-info.json")

    # url list for check_urls.py
    with open(os.path.join(ROOT, "tools", "download_urls.txt"), "w") as f:
        f.write("\n".join(sorted(set(GITHUB_ASSETS))) + "\n")
    print("Wrote tools/download_urls.txt (%d unique URLs)" % len(set(GITHUB_ASSETS)))

    if not apps_only:
        build_t3x(os.path.join(ROOT, "icons", "pinky-store.t3x"))


if __name__ == "__main__":
    main()
