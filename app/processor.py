import re
import pickle
import faiss
from docx import Document
from docx.enum.text import WD_COLOR_INDEX
from sentence_transformers import SentenceTransformer
from openai import OpenAI
from pathlib import Path

# Initialize RAG components
model = SentenceTransformer("all-MiniLM-L6-v2")

# Load FAISS index and source chunks safely
try:
    index = faiss.read_index("data/adgm_index.bin")
except Exception as e:
    print(f"Error loading FAISS index: {e}")
    index = None

try:
    with open("data/adgm_docs.pkl", "rb") as f:
        source_chunks = pickle.load(f)
except Exception as e:
    print(f"Error loading source chunks pickle: {e}")
    source_chunks = []

client = OpenAI()

def rag_review(paragraph):
    if not index or not source_chunks:
        return "RAG components not loaded properly."

    q = model.encode([paragraph])
    D, I = index.search(q, k=2)

    if len(I[0]) == 0 or I[0][0] == -1:
        context = "No relevant context found."
    else:
        context = "\n".join([source_chunks[i] for i in I[0]])

    prompt = (
        f"Check if this paragraph complies with ADGM rules:\n\n{paragraph}\n\n"
        f"Use this ADGM context:\n{context}\n\n"
        f"Respond with specific compliance notes or missing elements."
    )

    try:
        resp = client.chat.completions.create(
            model="gpt-4o",
            messages=[{"role": "user", "content": prompt}]
        )
        return resp.choices[0].message.content.strip()
    except Exception as e:
        print(f"OpenAI API call failed: {e}")
        return "Failed to get AI review."

def mark_docx(in_path, flags, out_path, missing_items=None):
    doc = Document(in_path)

    for para in doc.paragraphs:
        if len(para.text.strip()) < 30:
            continue

        try:
            for f in flags:
                if re.search(f["pattern"], para.text.lower()):
                    for run in para.runs:
                        run.font.bold = True
                        run.font.highlight_color = WD_COLOR_INDEX.YELLOW
                    break

            note = rag_review(para.text)
            if note:
                para.add_run(f"\n🧠 ADGM Review: {note}").italic = True
        except Exception as e:
            print(f"Error processing paragraph: {e}")
            continue

    doc.add_page_break()
    doc.add_heading("📋 Automated Compliance Summary", level=1)

    doc.add_heading("❌ Missing Checklist Items", level=2)
    if missing_items:
        for item in missing_items:
            doc.add_paragraph(f"- {item}", style="List Bullet")
    else:
        doc.add_paragraph("✅ All checklist items appear to be present.")

    doc.add_heading("⚠️ Detected Red Flags", level=2)
    if flags:
        for i, f in enumerate(flags, start=1):
            count = len(f.get("matches", []))
            doc.add_paragraph(f"{i}. Pattern: {f['pattern']} — Found: {count} occurrence(s)")
    else:
        doc.add_paragraph("✅ No red flag terms detected.")

    doc.save(out_path)

def find_flags(path):
    red_flags = [
        {"pattern": r"\bunauthorized\b", "matches": []},
        {"pattern": r"\bfraud\b", "matches": []},
    ]

    doc = Document(path)

    for para in doc.paragraphs:
        for f in red_flags:
            if re.search(f["pattern"], para.text.lower()):
                f.setdefault("matches", []).append(para.text)

    return red_flags

def find_missing_items(path):
    required_items = ["Shareholder", "Incorporation", "Board Resolution"]
    found_items = []

    doc = Document(path)
    all_text = "\n".join([p.text for p in doc.paragraphs]).lower()

    for item in required_items:
        if item.lower() in all_text:
            found_items.append(item)

    return list(set(required_items) - set(found_items))

def process_document(path):
    out_path = str(Path(path).with_name(Path(path).stem + "_reviewed.docx")).replace("uploads", "adgm_docs")
    flags = find_flags(path)
    missing = find_missing_items(path)

    mark_docx(path, flags, out_path, missing_items=missing)

    summary = {
        "red_flags_found": sum(len(f.get("matches", [])) for f in flags),
        "missing_items": missing,
    }

    return summary, out_path
