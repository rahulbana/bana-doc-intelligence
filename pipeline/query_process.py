from embeddings.encoder import embed_texts
from vectorstore.chroma_store import ChromaStore
from core.llm import generate_result

def search_and_answer(query: str, top_k: int = 5):
    query_vec = embed_texts([query])[0]
    cs = ChromaStore()
    results = cs.query(query_vec, top_k=top_k)
    # print(results)
    # print(len(results['documents']))
    # for i in results['documents']:
    #     print("==" * 30)
    #     print(i)
    result = generate_result(results['documents'][0], query)
    return result

