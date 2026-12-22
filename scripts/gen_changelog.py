"""MkDocs hook: writes docs/changelog.md (English) and docs/changelog.zh_TW.md from riserbot-os release notes.

Each release-notes file holds English, a line with ---, then Traditional Chinese.
Set RISERBOT_OS_DIR to the riserbot-os checkout (default: ../riserbot-os).
The generated files are git-ignored.
"""
import os
import re
from pathlib import Path


os_dir = Path(os.environ.get("RISERBOT_OS_DIR", Path(__file__).resolve().parents[2] / "riserbot-os"))
notes_dir = os_dir / "release-notes"
files = sorted(notes_dir.glob("v*.md"), reverse=True) if notes_dir.is_dir() else []

REPO = "https://github.com/the-riser-bot/riserbot-os"

TEXT = {
    "zh": {
        "title": "# 更新歷史",
        "intro": "來源：[riserbot-os](%s) 的 `release-notes/`（每個 tag 一份，中英雙語），建置本站時自動產生。" % REPO,
        "ota": "OTA 升級方式見[安裝與設定樹莓派](user/install-pi.md)。",
        "missing": "找不到 release notes",
        "missing_body": "請設定環境變數 `RISERBOT_OS_DIR` 指向 riserbot-os 的 checkout。",
        "release": "Release",
    },
    "en": {
        "title": "# Changelog",
        "intro": "Source: `release-notes/` of [riserbot-os](%s) (one bilingual file per tag), generated when the site is built." % REPO,
        "ota": "See [Install and set up the Raspberry Pi](user/install-pi.md) for how to update over OTA.",
        "missing": "Release notes not found",
        "missing_body": "Set the `RISERBOT_OS_DIR` environment variable to a riserbot-os checkout.",
        "release": "Release",
    },
}


def clean(text):
    """Drop the top-level section heading, strip HTML comments."""
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    text = re.sub(r"^## .*\n", "", text, count=1, flags=re.M)
    return text.strip()


def indent(text):
    return "\n".join(("    " + line) if line.strip() else "" for line in text.splitlines())


def build(lang):
    t = TEXT[lang]
    out = [t["title"], "", t["intro"], t["ota"], ""]
    if not files:
        out += ['!!! warning "%s"' % t["missing"], "    " + t["missing_body"], ""]
    for f in files:
        parts = re.split(r"^---\s*$", f.read_text(encoding="utf-8"), maxsplit=1, flags=re.M)
        en = clean(parts[0])
        zh = clean(parts[1]) if len(parts) > 1 else en
        body = zh if lang == "zh" else en
        out += [
            "## %s" % f.stem, "",
            "[%s](%s/releases/tag/%s)" % (t["release"], REPO, f.stem), "",
            body, "",
        ]
    return "\n".join(out)


def on_pre_build(config):
    docs = Path(config["docs_dir"])
    for lang, name in (("zh", "changelog.zh_TW.md"), ("en", "changelog.md")):
        (docs / name).write_text(build(lang), encoding="utf-8")
