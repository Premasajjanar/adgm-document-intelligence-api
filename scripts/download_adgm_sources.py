import os
import re
import requests
from PyPDF2 import PdfReader

# Step 1: Load the PDF
pdf_path = "data/Data Sources.pdf"  # Your uploaded file
output_dir = "data/sources"
os.makedirs(output_dir, exist_ok=True)

# Step 2: Extract all unique URLs from the PDF
def extract_links_from_pdf(path):
    reader = PdfReader(path)
    links = set()
    for page in reader.pages:
        text = page.extract_text()
        print("📄 PAGE TEXT:\n", text)

        if text:
            matches = re.findall(r'https?://[^\s)]+', text)
            for url in matches:
                if url.lower().endswith((".pdf", ".docx")):
                    links.add(url)
    return list(links)

# Step 3: Download each document
def download_file(url, output_folder):
    filename = url.split("/")[-1].split("?")[0]
    filepath = os.path.join(output_folder, filename)

    try:
        print(f"⬇️ Downloading: {filename}")
        response = requests.get(url, timeout=15)
        response.raise_for_status()
        with open(filepath, "wb") as f:
            f.write(response.content)
        print(f"✅ Saved to: {filepath}")
    except Exception as e:
        print(f"❌ Failed to download {url}: {e}")

# Step 4: Run it
if __name__ == "__main__":
    links = extract_links_from_pdf(pdf_path)
    print(f"🔗 Found {len(links)} ADGM files to download.\n")

    for link in links:
        download_file(link, output_dir)
