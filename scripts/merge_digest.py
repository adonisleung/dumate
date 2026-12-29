#!/usr/bin/env python3
"""把 digest/*.md 里的待并入条目并进四个分类文件，并刷新 Star / 更新 README 统计。

在 clone 下来的仓库根目录执行：`python scripts/merge_digest.py`（Python 3.10+，无第三方依赖）。
本地已用 2026-12-28 06:30 与 2026-12-29 06:30 两份真实 digest 跑通：17 条全部正确插入、
10 条 Star 刷新、重复 0 条，二次执行幂等（候选 0）。

约定：
- 去重以「链接（GitHub URL / 原文链接）或名称」为唯一键，命中即跳过；
- 新条目按 digest 里标注的 `## <文件> → <分节>` 插入到对应分节末尾；
- Star 刷新只改标题里的数字，保留「收录」日期，追加「更新」日期；
- 已并入的 digest 会在文末标记，脚本可反复运行；
- 类目新增配额不在本脚本校验：配额由生成 digest 的 agent 负责。
"""
from __future__ import annotations

import re
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CATEGORY_FILES = ["skills.md", "mcp.md", "image-prompts.md", "community.md"]
CST = timezone(timedelta(hours=8))
MARK = "已并入："


def norm_url(u: str) -> str:
    u = u.strip().strip("()<>[]【】，。、;；")
    u = u.rstrip("/")
    u = re.sub(r"^https?://", "", u, flags=re.I)
    u = re.sub(r"^(www\.|raw\.)", "", u, flags=re.I)
    return u.lower()


URL_RE = re.compile(r"https?://[^\s()<>【】「」，。、;；]+")
GH_RE = re.compile(r"github\.com/([\w.-]+)/([\w.-]+)", re.I)


def keys_from_text(text: str) -> set[str]:
    out: set[str] = set()
    for u in URL_RE.findall(text):
        out.add(norm_url(u))
        m = GH_RE.search(u)
        if m:
            out.add(f"{m.group(1).lower()}/{m.group(2).lower().removesuffix('.git')}")
    return out


def entry_name(heading: str) -> str:
    t = heading.lstrip("#").strip()
    t = re.sub(r"\s+—\s+[\d,]+\s*★\s*$", "", t)
    return re.sub(r"\s+—\s*$", "", t).strip()


def name_key(s: str) -> str:
    s = re.sub(r"[（(].*?[)）]", "", s.lower())
    return re.sub(r"[\s·,，。、`'\"“”‘’\-—_/]+", "", s)


def parse_entries(lines: list[str]) -> list[tuple[int, int]]:
    spans, n, i = [], len(lines), 0
    while i < n:
        if lines[i].startswith("### "):
            j = i + 1
            while j < n and not lines[j].startswith("### ") and not lines[j].startswith("## "):
                if lines[j].strip() == "---":
                    break
                j += 1
            spans.append((i, j))
            i = j
        else:
            i += 1
    return spans


def file_keys(lines: list[str]) -> tuple[set[str], set[str]]:
    url_keys: set[str] = set()
    names: set[str] = set()
    for a, b in parse_entries(lines):
        url_keys |= keys_from_text("\n".join(lines[a:b]))
        names.add(name_key(entry_name(lines[a])))
    return url_keys, names


def section_bounds(lines: list[str], section: str) -> tuple[int, int] | None:
    start = next((i for i, ln in enumerate(lines) if ln.startswith("## ") and ln[3:].strip() == section), None)
    if start is None:
        return None
    end = next((j for j in range(start + 1, len(lines)) if lines[j].startswith("## ")), len(lines))
    return start, end


def insert_block(lines: list[str], section: str, block: list[str]) -> bool:
    bounds = section_bounds(lines, section)
    if bounds is None:
        return False
    k = bounds[1]
    while k > 0 and not lines[k - 1].strip():
        k -= 1
    lines[k:k] = [""] + block
    return True


HEAD_RE = re.compile(r"^(##+)\s+(.*)$")
SPLIT_RE = re.compile(r"^(?P<file>[\w.-]+\.md)\s*→\s*(?P<rest>.*)$")


def merge_digest(path: Path, stats: dict) -> bool:
    raw = path.read_text(encoding="utf-8")
    if MARK in raw:
        return False
    m = re.match(r"(\d{4}-\d{2}-\d{2})", path.name)
    date = m.group(1) if m else datetime.now(CST).strftime("%Y-%m-%d")
    lines = raw.splitlines()
    cur_file = cur_section = None
    queue: list[tuple[str, str, list[str]]] = []
    i = 0
    while i < len(lines):
        ln = lines[i]
        hm = HEAD_RE.match(ln)
        if hm and len(hm.group(1)) == 2:
            sm = SPLIT_RE.match(hm.group(2).strip())
            cur_file, cur_section = (sm.group("file"), sm.group("rest").strip()) if sm else (None, None)
        elif ln.startswith("### ") and cur_file in CATEGORY_FILES and cur_section:
            if not cur_section.startswith("本类无") and "Star 刷新队列" not in cur_section:
                j = i + 1
                while j < len(lines) and not lines[j].startswith("### ") and not lines[j].startswith("## "):
                    if lines[j].strip() == "---":
                        break
                    j += 1
                block = lines[i:j]
                while block and not block[-1].strip():
                    block.pop()
                queue.append((cur_file, cur_section, block))
                stats["queued"] += 1
                i = j
                continue
        i += 1

    files = {f: (ROOT / f).read_text(encoding="utf-8").splitlines() for f in CATEGORY_FILES}
    added: list[str] = []
    skipped: list[str] = []
    for fname, section, block in queue:
        fl = files[fname]
        url_keys, names = file_keys(fl)
        hk = keys_from_text("\n".join(block))
        nk = name_key(entry_name(block[0]))
        is_template = entry_name(block[0]).startswith("模板")
        if (nk in names) if is_template else (nk in names or bool(hk & url_keys)):
            skipped.append(f"{fname}: {entry_name(block[0])}")
            continue
        if not insert_block(fl, section, block):
            stats["missing_sections"].append(f"{fname} → {section}")
            skipped.append(f"{fname}: {entry_name(block[0])}（分节不存在）")
            continue
        added.append(f"{fname}: {entry_name(block[0])}")
        stats.setdefault("by_file", {}).setdefault(fname, []).append(entry_name(block[0]))

    refreshed: list[str] = []
    in_table = False
    for ln in lines:
        if ln.startswith("#"):
            in_table = "Star 刷新队列" in ln
            continue
        if not in_table or not ln.startswith("|"):
            continue
        cells = [c.strip() for c in ln.strip().strip("|").split("|")]
        if len(cells) < 4:
            continue
        fname, entry, _old, new = cells[:4]
        if fname not in CATEGORY_FILES or not re.fullmatch(r"[\d,]+", new):
            continue
        fl = files[fname]
        pat = re.compile(r"^### " + re.escape(entry) + r"\s+—\s+[\d,]+\s*★\s*$")
        for idx, line in enumerate(fl):
            if pat.match(line.strip()):
                fl[idx] = f"### {entry} — {int(new.replace(',', '')):,} ★"
                end = idx + 1
                while end < len(fl) and not fl[end].startswith("### ") and not fl[end].startswith("## "):
                    end += 1
                if not any(l.strip() == f"- 更新：{date}" for l in fl[idx + 1:end]):
                    k = end
                    while k > idx and not fl[k - 1].strip():
                        k -= 1
                    fl.insert(k, f"- 更新：{date}")
                refreshed.append(f"{fname}: {entry} → {int(new.replace(',', '')):,}")
                break

    for f, fl in files.items():
        (ROOT / f).write_text("\n".join(fl).rstrip() + "\n", encoding="utf-8")

    with path.open("a", encoding="utf-8") as fh:
        fh.write(f"\n\n> {MARK}{datetime.now(CST).strftime('%Y-%m-%d %H:%M')}（scripts/merge_digest.py 自动处理，勿再手工并入）\n")

    stats["added"] += added
    stats["refreshed"] += refreshed
    stats["skipped"] += skipped
    print(f"[{path.name}] 新增 {len(added)} / 刷新 {len(refreshed)} / 跳过 {len(skipped)}")
    for a in added:
        print(f"  + {a}")
    for s in skipped:
        print(f"  = {s}")
    return bool(added or refreshed)


def update_readme(stats: dict) -> None:
    readme_p = ROOT / "README.md"
    if not readme_p.exists():
        return
    rl = readme_p.read_text(encoding="utf-8").splitlines()
    counts, tpl = {}, 0
    for f in CATEGORY_FILES:
        heads = [l for l in (ROOT / f).read_text(encoding="utf-8").splitlines() if l.startswith("### ")]
        if f == "image-prompts.md":
            tpl = len([h for h in heads if h.startswith("### 模板")])
            counts[f] = len(heads) - tpl
        else:
            counts[f] = len(heads)
    rows = {
        "| [skills.md]": f"| [skills.md](skills.md) | Agent Skill 与插件仓库（官方 / 单点能力 / 候选） | {counts['skills.md']} |",
        "| [mcp.md]": f"| [mcp.md](mcp.md) | MCP 服务器、垂直领域与调试评测工具 | {counts['mcp.md']} |",
        "| [image-prompts.md]": f"| [image-prompts.md](image-prompts.md) | 生图提示词库与可复用模板 | {counts['image-prompts.md']} 库 + {tpl} 模板 |",
        "| [community.md]": f"| [community.md](community.md) | 小红书、腾讯 SkillHub、国内社区工具 | {counts['community.md']} |",
    }
    now = datetime.now(CST).strftime("%Y-%m-%d %H:%M")
    by = {f: len(v) for f, v in stats.get("by_file", {}).items()}
    note = (
        f"- {now}：自动并入 digest {len(stats['added'])} 条（skills {by.get('skills.md', 0)} / "
        f"mcp {by.get('mcp.md', 0)} / image-prompts {by.get('image-prompts.md', 0)} / "
        f"community {by.get('community.md', 0)}），刷新 Star {len(stats['refreshed'])} 条，"
        f"跳过重复或分节缺失 {len(stats['skipped'])} 条（scripts/merge_digest.py）。"
    )
    out = []
    for line in rl:
        if line.startswith("最近更新："):
            line = f"最近更新：{now}（Asia/Shanghai）"
        for prefix, new_row in rows.items():
            if line.startswith(prefix):
                line = new_row
                break
        out.append(line)
    for idx, line in enumerate(out):
        if line.strip() == "## 更新日志":
            out.insert(idx + 2, note)
            break
    readme_p.write_text("\n".join(out).rstrip() + "\n", encoding="utf-8")


def main() -> int:
    stats: dict = {"queued": 0, "added": [], "refreshed": [], "skipped": [], "missing_sections": []}
    changed = False
    for p in sorted((ROOT / "digest").glob("*.md")):
        changed |= merge_digest(p, stats)
    if stats.get("added") or stats.get("refreshed"):
        update_readme(stats)
    for s in stats["missing_sections"]:
        print(f"  ! 分节缺失：{s}")
    print(f"合计：候选 {stats['queued']} / 新增 {len(stats['added'])} / 刷新 {len(stats['refreshed'])} / 跳过 {len(stats['skipped'])}")
    return 0 if (changed or not stats["queued"]) else 1


if __name__ == "__main__":
    sys.exit(main())
