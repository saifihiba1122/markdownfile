import os
from pathlib import Path
from dotenv import load_dotenv
from PyPDF2 import PdfReader
import re
import shutil

# -------------------------------
# LOAD ENV VARIABLES
# -------------------------------
load_dotenv()
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
if not GOOGLE_API_KEY:
    raise ValueError("GOOGLE_API_KEY missing in .env")

# -------------------------------
# CONFIGURATION
# -------------------------------
PDF_FOLDER = Path(r"D:\colossal\data\pdfs")           # folder with PDF files
MARKDOWN_FOLDER = Path(r"D:\colossal\data\markdown_chunks")  # Markdown chunks

MAX_CHARS_PER_CHUNK = 3000  # max characters per chunk

# Delete old Markdown folder if exists, then recreate
if MARKDOWN_FOLDER.exists():
    shutil.rmtree(MARKDOWN_FOLDER)
MARKDOWN_FOLDER.mkdir(parents=True, exist_ok=True)

# -------------------------------
# HELPER FUNCTIONS
# -------------------------------
def pdf_to_topic_chunks(pdf_path, max_chars=MAX_CHARS_PER_CHUNK):
    """Convert PDF into topic-wise chunks based on headings"""
    reader = PdfReader(str(pdf_path))
    full_text = ""
    for page in reader.pages:
        text = page.extract_text()
        if text:
            full_text += text + "\n"

    # Split by headings/sections (Chapter, Section, ##, ###)
    chunks = re.split(r"(?=\n(?:Chapter|Section|##|###))", full_text)

    # Further split large chunks
    final_chunks = []
    for chunk in chunks:
        chunk = chunk.strip()
        if not chunk:
            continue
        start = 0
        while start < len(chunk):
            end = min(start + max_chars, len(chunk))
            final_chunks.append(chunk[start:end])
            start = end
    return final_chunks

def save_markdown_chunks(chunks, pdf_name):
    """Save each chunk as Markdown file"""
    md_files = []
    for i, chunk in enumerate(chunks, start=1):
        md_file = MARKDOWN_FOLDER / f"{pdf_name}_chunk_{i}.md"
        with open(md_file, "w", encoding="utf-8") as f:
            f.write(chunk)
        md_files.append(md_file)
    return md_files

# -------------------------------
# MAIN SCRIPT
# -------------------------------
def main():
    pdf_files = list(PDF_FOLDER.glob("*.pdf"))
    if not pdf_files:
        print("No PDFs found in the folder!")
        return

    # Process ALL PDFs in the folder
    for pdf_file in pdf_files:
        print(f"Processing PDF: {pdf_file.name}")

        chunks = pdf_to_topic_chunks(pdf_file)
        print(f"  Total chunks created: {len(chunks)}")

        save_markdown_chunks(chunks, pdf_file.stem)
        print(f"  Markdown chunks saved for {pdf_file.name}\n")

if __name__ == "__main__":
    main()
