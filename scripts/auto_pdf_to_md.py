import fitz # PyMuPDF
from pathlib import Path
import re

PDF_DIR = Path("data/pdfs")
MD_DIR = Path("data/markdown")
README_PATH = Path("README.md")

MD_DIR.mkdir(parents=True, exist_ok=True)

def clean_text(text: str) -> str:
    """
    Minimal cleaning to avoid data loss
    """
    text = re.sub(r'\n{3,}', '\n\n', text)   # extra newlines
    text = text.replace('\t', ' ')
    return text.strip()

def extract_text(pdf_path: Path) -> str:
    doc = fitz.open(pdf_path)
    full_text = ""
    for page in doc:
        full_text += page.get_text() + "\n"
    return clean_text(full_text)

def create_md(pdf_path: Path):
    text = extract_text(pdf_path)

    chapter_name = pdf_path.stem.lower().replace(" ", "-")
    chapter_dir = MD_DIR / chapter_name
    chapter_dir.mkdir(exist_ok=True)

    md_path = chapter_dir / f"{chapter_name}.md"

    front_matter = f"""---
title: "{pdf_path.stem}"
source: "{pdf_path.name}"
type: "physics_content"
---

# {pdf_path.stem}

"""

    with open(md_path, "w", encoding="utf-8") as f:
        f.write(front_matter)
        f.write(text)

    return chapter_name, md_path

def update_readme(entries):
    lines = [
        "# Physics Markdown Project\n",
        "Automatically generated physics book from PDFs.\n",
        "## Chapters\n"
    ]

    for chapter, path in entries:
        rel_path = path.as_posix()
        lines.append(f"- [{chapter}]({rel_path})\n")

    with open(README_PATH, "w", encoding="utf-8") as f:
        f.writelines(lines)

def main():
    entries = []

    for pdf in PDF_DIR.glob("*.pdf"):
        print(f" Processing: {pdf.name}")
        chapter, md_path = create_md(pdf)
        entries.append((chapter, md_path))

    update_readme(entries)
    print(" All PDFs converted successfully")

if __name__ == "__main__":
    main()
