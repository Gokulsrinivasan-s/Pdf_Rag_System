from pypdf import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
llm = genai.GenerativeModel("gemini-2.5-flash")

embedding_model = SentenceTransformer("all-MiniLM-L6-v2")


def create_vector_store(pdf_files):

    all_chunks = []
    all_sources = []

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    for pdf in pdf_files:

        reader = PdfReader(pdf)
        text = ""

        for page in reader.pages:
            if page.extract_text():
                text += page.extract_text()

        chunks = splitter.split_text(text)

        for chunk in chunks:
            all_chunks.append(chunk)
            all_sources.append(pdf.name)

    embeddings = embedding_model.encode(
        all_chunks,
        convert_to_numpy=True
    )

    index = faiss.IndexFlatL2(embeddings.shape[1])
    index.add(np.array(embeddings))

    return index, all_chunks, all_sources


def ask_question(question, index, chunks, sources):

    query_embedding = embedding_model.encode(
        [question],
        convert_to_numpy=True
    )

    distances, indices = index.search(query_embedding, k=5)

    context_list = []
    retrieved_sources = []

    for i, idx in enumerate(indices[0]):
        if distances[0][i] > 1.2:
            continue

        context_list.append(chunks[idx])
        retrieved_sources.append(sources[idx])

    context = "\n\n".join(context_list)

    prompt = f"""
You are a strict RAG assistant.

RULES:
- Use ONLY context
- If not found say "Not found in PDF"

CONTEXT:
{context}

QUESTION:
{question}

Answer:
"""

    response = llm.generate_content(prompt)

    return response.text, list(set(retrieved_sources))