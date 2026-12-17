#!/usr/bin/env python3
"""Kiểm tra cú pháp diagram-as-code (Mermaid, PlantUML) trước khi giao cho người dùng.

Cách dùng:
    python check_diagrams.py docs/diagrams            # quét thư mục (đệ quy)
    python check_diagrams.py a.md b.mmd c.puml         # hoặc từng file
    python check_diagrams.py --json docs/diagrams      # kết quả dạng JSON

Nhận: .md (các khối ```mermaid / ```plantuml / ```puml), .mmd/.mermaid (Mermaid), .puml/.plantuml/.pu (PlantUML).

Mức kiểm tra (nói rõ để không báo "đã render" khi chưa render):
  Mermaid  : parse bằng chính parser của Mermaid (cần Node.js; lần đầu tự `npm install mermaid jsdom`
             vào thư mục cache, ~30 MB). Bắt được lỗi cú pháp thật, KHÔNG kiểm tra layout/hiển thị.
  PlantUML : nếu có `java` + plantuml.jar (biến môi trường PLANTUML_JAR) hoặc lệnh `plantuml` thì chạy
             kiểm tra cú pháp thật; nếu không thì chỉ chạy "lint tĩnh" (lỗi phổ biến) - kết quả này
             chỉ là gợi ý, KHÔNG thay cho việc render.

Exit code: 0 = không có lỗi; 1 = có lỗi; 2 = lỗi sử dụng.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from dataclasses import dataclass, field
from pathlib import Path

FENCE_RE = re.compile(r"^```[ \t]*([A-Za-z0-9_+-]+)[^\n]*\n(.*?)^```[ \t]*$", re.S | re.M)
MERMAID_LANGS = {"mermaid"}
PLANT_LANGS = {"plantuml", "puml", "uml"}
MERMAID_EXT = {".mmd", ".mermaid"}
PLANT_EXT = {".puml", ".plantuml", ".pu", ".iuml"}


@dataclass
class Block:
    path: Path
    kind: str  # "mermaid" | "plantuml"
    code: str
    line: int  # dòng bắt đầu trong file (1-based)
    ident: str = ""
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    engine: str = ""  # cách đã kiểm tra: "mermaid-parser" | "plantuml" | "lint"


# --------------------------------------------------------------------------- thu thập khối
def collect(paths: list[str]) -> list[Block]:
    files: list[Path] = []
    for p in paths:
        pp = Path(p)
        if pp.is_dir():
            for ext in (".md", *MERMAID_EXT, *PLANT_EXT):
                files.extend(sorted(pp.rglob(f"*{ext}")))
        elif pp.is_file():
            files.append(pp)
        else:
            print(f"[!] Không tìm thấy: {p}", file=sys.stderr)
    blocks: list[Block] = []
    for f in dict.fromkeys(files):
        text = f.read_text(encoding="utf-8", errors="replace")
        ext = f.suffix.lower()
        if ext in MERMAID_EXT:
            blocks.append(Block(f, "mermaid", text, 1))
        elif ext in PLANT_EXT:
            blocks.append(Block(f, "plantuml", text, 1))
        elif ext == ".md":
            for m in FENCE_RE.finditer(text):
                lang = m.group(1).lower()
                kind = "mermaid" if lang in MERMAID_LANGS else "plantuml" if lang in PLANT_LANGS else None
                if kind:
                    line = text.count("\n", 0, m.start()) + 2
                    blocks.append(Block(f, kind, m.group(2), line))
    for i, b in enumerate(blocks):
        b.ident = f"{i}:{b.path.name}:{b.line}"
    return blocks


# --------------------------------------------------------------------------- Mermaid
def validator_home() -> Path:
    env = os.environ.get("DIAGRAM_VALIDATOR_HOME")
    if env:
        return Path(env)
    base = os.environ.get("LOCALAPPDATA") or os.environ.get("XDG_CACHE_HOME") or str(Path.home() / ".cache")
    return Path(base) / "diagram-designer" / "validator"


def ensure_mermaid_runtime() -> tuple[Path | None, str]:
    node = shutil.which("node")
    npm = shutil.which("npm")
    if not node:
        return None, "không có Node.js"
    home = validator_home()
    if not (home / "node_modules" / "mermaid").exists():
        if not npm:
            return None, "không có npm để cài mermaid"
        home.mkdir(parents=True, exist_ok=True)
        print(f"[i] Lần đầu: cài mermaid + jsdom vào {home} (cần mạng, ~30 MB)...", file=sys.stderr)
        (home / "package.json").write_text('{"name":"diagram-validator","private":true,"type":"module"}', encoding="utf-8")
        r = subprocess.run([npm, "install", "--no-audit", "--no-fund", "mermaid", "jsdom"], cwd=home,
                           capture_output=True, text=True)
        if r.returncode != 0:
            return None, "npm install thất bại: " + (r.stderr or r.stdout)[-300:]
    shutil.copyfile(Path(__file__).with_name("mermaid_parse.mjs"), home / "mermaid_parse.mjs")
    return home, ""


def check_mermaid(blocks: list[Block]) -> str:
    """Trả về ghi chú nếu phải bỏ qua parser; còn lại gán kết quả vào blocks."""
    todo = [b for b in blocks if b.kind == "mermaid"]
    if not todo:
        return ""
    home, why = ensure_mermaid_runtime()
    if home is None:
        for b in todo:
            b.engine = "skipped"
            b.warnings.append(f"Chưa kiểm tra được cú pháp Mermaid ({why}).")
        return why
    payload = json.dumps([{"id": b.ident, "code": b.code} for b in todo])
    r = subprocess.run([shutil.which("node"), "mermaid_parse.mjs"], cwd=home, input=payload,
                       capture_output=True, text=True, encoding="utf-8")
    if r.returncode != 0:
        why = "node lỗi: " + (r.stderr or "")[-300:]
        for b in todo:
            b.engine = "skipped"
            b.warnings.append(f"Chưa kiểm tra được cú pháp Mermaid ({why}).")
        return why
    out = {x["id"]: x for x in json.loads(r.stdout)}
    for b in todo:
        res = out.get(b.ident, {"ok": False, "error": "không có kết quả"})
        b.engine = "mermaid-parser"
        if not res["ok"]:
            b.errors.append(res["error"])
    return ""


# --------------------------------------------------------------------------- PlantUML
START_RE = re.compile(r"^\s*@start(\w+)", re.M)


def lint_plantuml(b: Block) -> None:
    code = b.code
    lines = code.splitlines()
    starts = START_RE.findall(code)
    if not starts:
        b.errors.append("Thiếu @startuml (hoặc @startchen/@startmindmap...).")
    for kind in set(starts):
        if not re.search(rf"^\s*@end{kind}\b", code, re.M):
            b.errors.append(f"Có @start{kind} nhưng thiếu @end{kind}.")
    if re.search(r"^\s*\(\*\)\s*-+>", code, re.M):
        b.errors.append("Dùng cú pháp activity cũ `(*) -->` (deprecated). Dùng `start` / `:hành động;` / `stop`.")
    if re.search(r"^\s*!include\s+https?://", code, re.M):
        b.warnings.append("`!include https://...` cần mạng lúc render; ưu tiên `!include <C4/C4_Container>` (stdlib).")
    # activity (cú pháp mới): hành động `:...;` phải kết thúc bằng ;
    if re.search(r"^\s*start\s*$", code, re.M) and re.search(r"^\s*(stop|end)\s*$", code, re.M):
        in_action = False
        for i, ln in enumerate(lines, 1):
            s = ln.strip()
            if not in_action and s.startswith(":"):
                in_action = True
            if in_action:
                if s.endswith(";"):
                    in_action = False
                elif i > 1 and re.match(r"^(if|else|elseif|endif|fork|end fork|fork again|while|endwhile|repeat|stop|end|\|)", s):
                    b.errors.append(f"Dòng {i}: hành động `:...` chưa kết thúc bằng `;`.")
                    in_action = False
        if in_action:
            b.errors.append("Hành động `:...` cuối cùng chưa kết thúc bằng `;`.")
        if len(re.findall(r"^\s*if\b", code, re.M)) != len(re.findall(r"^\s*endif\b", code, re.M)):
            b.errors.append("Số `if` và `endif` không khớp.")
        if len(re.findall(r"^\s*fork\b(?! again)", code, re.M)) != len(re.findall(r"^\s*end fork\b|^\s*end merge\b", code, re.M)):
            b.errors.append("Số `fork` và `end fork` không khớp.")
    # ngoặc nhọn cân bằng (class/component/package/entity)
    # (chỉ đếm `{` cuối dòng và `}` đứng riêng một dòng, để không nhầm với ký hiệu crow's foot `}o`, `o{`)
    n_open = sum(1 for ln in lines if ln.rstrip().endswith("{"))
    n_close = sum(1 for ln in lines if ln.strip() == "}")
    if n_open != n_close:
        b.warnings.append(f"Số khối mở `{{` ({n_open}) và đóng `}}` ({n_close}) không khớp.")
    # sequence: alt/loop/opt/par/group/critical/break phải có `end`
    opens = len(re.findall(r"^\s*(alt|opt|loop|par|group|critical|break)\b", code, re.M))
    ends = len(re.findall(r"^\s*end\s*$", code, re.M))
    if opens and "start" not in [x.strip() for x in lines] and opens != ends:
        b.warnings.append(f"Khối alt/opt/loop/par/group: {opens} mở nhưng {ends} `end` (kiểm tra thủ công).")
    if re.search(r"^\s*usecase\b|\(.+\)\s*\.>", code, re.M) is None and re.search(r"<<\s*(include|extend)\s*>>", code):
        b.warnings.append("Có <<include>>/<<extend>> nhưng không thấy quan hệ use case `.>`.")
    b.engine = "lint"


def plantuml_runner() -> list[str] | None:
    exe = shutil.which("plantuml")
    if exe:
        return [exe]
    jar = os.environ.get("PLANTUML_JAR")
    java = shutil.which("java")
    if jar and java and Path(jar).exists():
        return [java, "-jar", jar]
    return None


def check_plantuml(blocks: list[Block]) -> str:
    todo = [b for b in blocks if b.kind == "plantuml"]
    if not todo:
        return ""
    runner = plantuml_runner()
    for b in todo:
        lint_plantuml(b)
        if runner:
            with tempfile.TemporaryDirectory() as td:
                f = Path(td) / "d.puml"
                f.write_text(b.code, encoding="utf-8")
                r = subprocess.run([*runner, "--check-syntax", str(f)], capture_output=True, text=True)
                text = (r.stdout + r.stderr).strip()
                if r.returncode != 0 or re.search(r"syntax error|error line", text, re.I):
                    b.errors.append("PlantUML báo lỗi: " + text[-300:])
                b.engine = "plantuml"
    if runner is None:
        return "không có PlantUML (java + PLANTUML_JAR hoặc lệnh plantuml); chỉ lint tĩnh"
    return ""


# --------------------------------------------------------------------------- báo cáo
def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("paths", nargs="+")
    ap.add_argument("--json", action="store_true", help="in kết quả dạng JSON")
    args = ap.parse_args()
    for stream in (sys.stdout, sys.stderr):  # console Windows mặc định không phải UTF-8
        try:
            stream.reconfigure(encoding="utf-8")
        except Exception:
            pass

    blocks = collect(args.paths)
    if not blocks:
        print("Không tìm thấy khối Mermaid/PlantUML nào.", file=sys.stderr)
        return 2
    notes = [n for n in (check_mermaid(blocks), check_plantuml(blocks)) if n]

    n_err = sum(1 for b in blocks if b.errors)
    if args.json:
        print(json.dumps([{"file": str(b.path), "line": b.line, "kind": b.kind, "engine": b.engine,
                           "errors": b.errors, "warnings": b.warnings} for b in blocks],
                         ensure_ascii=False, indent=2))
    else:
        for b in blocks:
            status = "LỖI" if b.errors else "OK "
            print(f"[{status}] {b.path}:{b.line}  {b.kind}  (kiểm tra bằng: {b.engine})")
            for e in b.errors:
                print(f"        ✗ {e}")
            for w in b.warnings:
                print(f"        ! {w}")
        print(f"\nTổng: {len(blocks)} khối, {n_err} khối lỗi.")
        for n in notes:
            print(f"Lưu ý: {n}")
        if any(b.engine == "lint" for b in blocks):
            print("Lưu ý: PlantUML mới được lint tĩnh, CHƯA render thật - đừng báo là đã render.")
    return 1 if n_err else 0


if __name__ == "__main__":
    sys.exit(main())
