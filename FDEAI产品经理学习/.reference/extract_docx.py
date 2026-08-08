"""Extract text from the three FDE .docx files into plain .md scratch files.

Used only for one-time ingestion into the FDEAI产品经理学习 vault. Not part of
the published skill.
"""
from pathlib import Path

from docx import Document

SRC_DIR = Path(r"C:\Users\yuhang\Downloads\AIDev\FDE_AI时代前沿部署工程师")
OUT_DIR = Path(r"C:\Git-repo-AI\AIAgentLearning\FDEAI产品经理学习\.reference\_raw")
OUT_DIR.mkdir(parents=True, exist_ok=True)

FILES = [
    "第二章：快速原型——两周交付MVP.docx",
    "第三章：最后一公里——部署的艺术.docx",
    "第四章：与客户并肩作战.docx",
]


def dump_one(name: str) -> Path:
    src = SRC_DIR / name
    doc = Document(src)
    out = OUT_DIR / (Path(name).stem + ".md")
    lines: list[str] = [f"# {Path(name).stem}", ""]
    for para in doc.paragraphs:
        text = para.text.rstrip()
        if not text:
            lines.append("")
            continue
        style = (para.style.name or "").lower() if para.style else ""
        if "heading 1" in style or "标题 1" in style:
            lines.append(f"## {text}")
        elif "heading 2" in style or "标题 2" in style:
            lines.append(f"### {text}")
        elif "heading 3" in style or "标题 3" in style:
            lines.append(f"#### {text}")
        elif "heading 4" in style or "标题 4" in style:
            lines.append(f"##### {text}")
        else:
            lines.append(text)
    out.write_text("\n".join(lines), encoding="utf-8")
    return out


for f in FILES:
    p = dump_one(f)
    print(f"wrote {p} ({p.stat().st_size} bytes)")
