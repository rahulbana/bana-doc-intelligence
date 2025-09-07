import os
import google.genai as genai

client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

def generate_result(query: str, documents: str):
    context = "\n\n".join(documents)
    #prompt = f"Based on the provided content, answer the question:\n\n{context}\n\nQ: {query}"
    # prompt = f"Summarize the information from the documents to answer the question. Use bullet points for the key facts. Question: {query}\n\nDocuments:\n{context}"
    #prompt = f"Answer the following question only using the provided documents. If the answer is not in the documents, state that you cannot find it. Question: {query}\n\nDocuments:\n{'\n'.join(documents)}"
    # prompt = f"""
    #             You are a document intelligence assistant. Your task is to accurately and concisely answer a user's question based only on the text provided in the following documents.
    #             Instructions:
    #             Read the documents carefully.
    #             Answer the user's question directly and concisely.
    #             Do not include any information that is not explicitly mentioned in the documents.
    #             If the answer is not present in the documents, respond with 'The answer is not available in the provided documents.'
    #             Avoid conversational filler or introductory phrases.
    #             Documents:
    #             {context}
    #             Question:
    #             {query}
    #             Answer:
    #         """
    prompt = f"""
                You are a document intelligence assistant. Your task is to accurately and concisely answer a user's question based only on the text provided in the following documents.
                Sometimes the documents may contain irrelevant or misleading information. Focus on extracting and synthesizing the relevant facts to provide a clear and accurate answer.
                Instructions:
                    Read the documents carefully.
                    Answer the user's question directly and concisely.
                    Do not include any information that is not explicitly mentioned in the documents.
                    If the answer is not present in the documents, respond with 'The answer is not available in the provided documents.'
                    Avoid conversational filler or introductory phrases.
                Documents:
                    {context}
                Question:
                    {query}
                Answer:
            """

    result = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=[prompt]
    )
    return result.text

