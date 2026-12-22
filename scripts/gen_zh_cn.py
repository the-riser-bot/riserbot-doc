"""MkDocs hook: writes a Simplified Chinese copy (name.zh_CN.md) of every Traditional Chinese page.

Runs before the build with OpenCC (tw2sp: Taiwan Traditional -> Simplified with mainland wording).
Source of truth stays the Traditional Chinese page; the *.zh_CN.md files are generated and git-ignored.
"""
from pathlib import Path

from opencc import OpenCC

_cc = OpenCC("tw2sp")

# OpenCC 的台灣用語轉換在技術文件裡有幾個不合適（例如 介面 會變成「接口」），先換成大陸慣用說法再轉簡體
_TERMS = {
    "介面": "界面", "協定": "協議", "取得": "獲取", "排解": "排除",
    "觸控": "觸摸", "區網": "局域網", "預設": "默認", "登入": "登錄",
}


def _convert(text):
    for k, v in _TERMS.items():
        text = text.replace(k, v)
    return _cc.convert(text)


def _is_source(p: Path) -> bool:
    # only name.zh_TW.md (Traditional Chinese) is a source; name.md is English, name.zh_CN.md is generated
    return p.name.endswith(".zh_TW.md")


def on_pre_build(config):
    docs = Path(config["docs_dir"])
    for p in docs.rglob("*.md"):
        if not _is_source(p):
            continue
        out = p.with_name(p.name[: -len(".zh_TW.md")] + ".zh_CN.md")
        out.write_text(_convert(p.read_text(encoding="utf-8")), encoding="utf-8")
