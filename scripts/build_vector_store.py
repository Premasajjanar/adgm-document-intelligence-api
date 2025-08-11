from langchain_community.document_loaders import PyPDFLoader, Docx2txtLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from sentence_transformers import SentenceTransformer
import faiss, pickle, os

# Step 1: Load all documents
loaders = []
source_dir = "data/sources"

for file in os.listdir(source_dir):
    path = os.path.join(source_dir, file)
    if file.endswith(".pdf"):
        loaders.append(PyPDFLoader(path))
    elif file.endswith(".docx"):
        loaders.append(Docx2txtLoader(path))

# Step 2: Split all documents
splitter = RecursiveCharacterTextSplitter(chunk_size=800, chunk_overlap=150)
documents = []
for loader in loaders:
    docs = loader.load()
    chunks = splitter.split_documents(docs)
    documents.extend(chunks)

# Step 3: Embed and store
texts = [doc.page_content for doc in documents]
model = SentenceTransformer('all-MiniLM-L6-v2')
embeddings = model.encode(texts)

index = faiss.IndexFlatL2(embeddings[0].shape[0])
index.add(embeddings)

# Save
faiss.write_index(index, "data/adgm_index.bin")
with open("data/adgm_docs.pkl", "wb") as f:
    pickle.dump(texts, f)

print(f"✅ {len(texts)} chunks added to RAG index.")
