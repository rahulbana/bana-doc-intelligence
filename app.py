import os
from dotenv import load_dotenv
load_dotenv(os.path.join(os.getcwd(), '.env'))

from embeddings.encoder import embed_texts
from ingest.loaders import load_docx, load_pdf, load_pptx, load_text, load_xlsx


def sample_of_embeddings():
    texts = [
        "Hello, how are you?",
        "I am fine, thank you.",
        "What about you?",
        "I am doing well too.",
    ]
    embeddings = embed_texts(texts)
    for text, emb in zip(texts, embeddings):
        print(f"Text: {text}\nEmbedding: {emb}\n")

def sample_of_loaders():
    # Sample usage of loaders
    file_path = '/Users/rahulsinghbana/projects/Learning-RAG/Doc Intel Rag App – Modular Python Project/mart/htmlelements.txt'
    text_data = load_text(file_path)
    print(text_data)
    print(f"Loaded {len(text_data)} entries from text file.")


def main():    
    sample_of_loaders()    


if __name__ == "__main__":
    main()

