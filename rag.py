import io, uuid, os
from pypdf import PdfReader
import chromadb
from sentence_transformers import SentenceTransformer

DB_DIR = "vector_store"
COLLECTION = "nova_knowledge"
_model = None

def embedder():
    global _model
    if _model is None:
        _model = SentenceTransformer("all-MiniLM-L6-v2")
    return _model

def collection():
    client = chromadb.PersistentClient(path=DB_DIR)
    return client.get_or_create_collection(COLLECTION)

def split_text(text, size=900, overlap=150):
    text = " ".join(text.split())
    return [text[i:i+size] for i in range(0, len(text), size-overlap) if text[i:i+size].strip()]

def index_pdf(pdf_bytes, filename):
    reader = PdfReader(io.BytesIO(pdf_bytes))
    text = "\n".join(page.extract_text() or "" for page in reader.pages)
    chunks = split_text(text)
    if not chunks:
        raise ValueError("No selectable text found. This PDF may be scanned.")
    model = embedder()
    col = collection()
    ids = [str(uuid.uuid4()) for _ in chunks]
    vectors = model.encode(chunks).tolist()
    col.add(ids=ids, documents=chunks, embeddings=vectors,
            metadatas=[{"source":filename} for _ in chunks])
    return len(chunks)

def answer_from_documents(client, question):
    col = collection()
    if col.count() == 0:
        return "Your knowledge base is empty. Upload a PDF in the Knowledge Base section first."
    vector = embedder().encode([question]).tolist()
    result = col.query(query_embeddings=vector, n_results=min(4, col.count()))
    docs = result.get("documents", [[]])[0]
    context = "\n\n".join(docs)
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=f"""Answer the question using ONLY the provided document excerpts.
If the answer is not present, say that the uploaded document does not contain enough information.
Cite the source filename when available.
DOCUMENT EXCERPTS:\n{context}\n\nQUESTION: {question}"""
    )
    return response.text
