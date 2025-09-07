import uuid
from ingest.loaders import load_docx, load_pdf, load_pptx, load_text, load_xlsx
from ingest.chunker import simple_overlap_chunks
from embeddings.encoder import embed_texts
from vectorstore.chroma_store import ChromaStore
from utils.clean_docs import clean_text


def process_document(file_path: str):
    docs = []
    if file_path.endswith('.pdf'):
        docs = load_pdf(file_path)
    elif file_path.endswith('.docx'):
        docs = load_docx(file_path)
    elif file_path.endswith('.pptx'):
        docs = load_pptx(file_path)
    elif file_path.endswith('.txt'):
        docs = load_text(file_path)
    elif file_path.endswith('.xlsx'):
        docs = load_xlsx(file_path)
    else:
        raise ValueError("Unsupported file format")

    for j, doc in enumerate(docs):
        docs[j]['text'] = clean_text(doc['text'])

    chunks = simple_overlap_chunks(pages=docs, doc_id=str(uuid.uuid4()))
    embeddings = embed_texts([k.text for k in chunks])
    for i, _ in enumerate(chunks):
        chunks[i].embed = embeddings[i]

    cs = ChromaStore()
    cs.add_chunks(chunks)

