import os
import json
from pathlib import Path
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from markdown import markdown
from bs4 import BeautifulSoup
from langchain_openai import ChatOpenAI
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
MARKDOWN_FOLDER = Path(r"D:\colossal\data\markdown_chunks")  # folder with Markdown chunks
OUTPUT_FOLDER = Path(r"D:\colossal\data\jsonl_output")       # JSONL output
OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)

N_GENERATIONS = 2  # number of diverse outputs per chunk

# -------------------------------
# INITIALIZE GEMINI 2.5 FLASH
# -------------------------------
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.7,
    google_api_key=GOOGLE_API_KEY
)

# -------------------------------
# HELPER FUNCTIONS
# -------------------------------
def markdown_to_text(md_content):
    """Convert Markdown to plain text for LLM input"""
    html = markdown(md_content)
    soup = BeautifulSoup(html, "html.parser")
    return soup.get_text(separator="\n")

def generate_chunk_qa(chunk_text, document_name, chunk_idx):
    """Generate Q/A and summary for a single chunk"""
    all_generations = []
    for gen in range(N_GENERATIONS):
        prompt = f"""
You are a professional academic assistant.
Generate Q/A pairs and a 2-3 sentence executive summary for this topic chunk.

Instructions:
- Each chunk should return a JSON object like this:
{{
  "page_qa_pairs": [
    {{"question": "...", "answer": "...", "type": "factual", "difficulty": "easy", "key_entities": ["..."]}},
    {{"question": "...", "answer": "...", "type": "analytical", "difficulty": "medium", "key_entities": ["..."]}}
    // ~20-70 pairs depending on chunk content
  ],
  "page_summary": "2-3 sentence executive summary of this chunk"
}}
- Include factual and analytical questions.
- Key entities should be proper nouns, gene names, or important concepts.
- Do NOT include explanations outside the JSON object.
- Provide diversity across generations.

Chunk content:
\"\"\"{chunk_text}\"\"\"
"""
        response = llm.invoke(prompt)
        response_text = response.content.strip()

        # Remove ```json wrapper if present
        if response_text.startswith("```json"):
            response_text = response_text[len("```json"):].rstrip("```").strip()

        try:
            json_data = json.loads(response_text)
            all_generations.append(json_data)
        except Exception as e:
            print(f"Parsing error doc {document_name} chunk {chunk_idx} gen {gen}: {e}")
            print("LLM output preview:", response_text[:200], "...")
    return all_generations

def flatten_and_save(all_chunks_qa, out_file, document_name):
    """Flatten chunk Q/A into JSONL format"""
    with open(out_file, "w", encoding="utf-8") as f:
        for chunk_idx, chunk_gens in enumerate(all_chunks_qa, start=1):
            for gen_idx, gen in enumerate(chunk_gens):
                for qa in gen.get("page_qa_pairs", []):
                    jsonl_obj = {
                        "document": document_name,
                        "page": chunk_idx,
                        "generation": gen_idx,
                        **qa
                    }
                    f.write(json.dumps(jsonl_obj, ensure_ascii=False) + "\n")

# -------------------------------
# MAIN SCRIPT
# -------------------------------
def main():
    md_files = sorted(MARKDOWN_FOLDER.glob("*.md"))
    if not md_files:
        print("No Markdown chunks found!")
        return

    document_name = md_files[0].stem.split("_chunk_")[0]  # base PDF name
    all_chunks_qa = []

    for i, md_file in enumerate(md_files, start=1):
        with open(md_file, "r", encoding="utf-8") as f:
            chunk_text = f.read()
        print(f"Generating Q/A for chunk {i}/{len(md_files)}...")
        chunk_qa = generate_chunk_qa(chunk_text, document_name, i)
        all_chunks_qa.append(chunk_qa)

    # Save JSONL
    output_file = OUTPUT_FOLDER / f"{document_name}_qa.jsonl"
    flatten_and_save(all_chunks_qa, output_file, document_name)
    print(f" Done — JSONL saved at {output_file}")

if __name__ == "__main__":
    main()
