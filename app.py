from flask import Flask, jsonify, render_template, request
from src.helper import download_hugging_face_embeddings
from langchain_pinecone import PineconeVectorStore
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage
from dotenv import load_dotenv
from src.prompt import *
import os
import re

load_dotenv()

app = Flask(__name__)

PINECONE_API_KEY = os.environ.get("PINECONE_API_KEY")
LLM_API_KEY = os.environ.get("KRUTIM_API_KEY") or os.environ.get("LLM_API_KEY") or os.environ.get("OPENAI_API_KEY")
LLM_BASE_URL = os.environ.get("KRUTIM_BASE_URL") or os.environ.get("LLM_BASE_URL") or os.environ.get("OPENAI_BASE_URL")
LLM_MODEL = os.environ.get("KRUTIM_MODEL") or os.environ.get("LLM_MODEL") or "openai/gpt-oss-20b"

os.environ["PINECONE_API_KEY"] = PINECONE_API_KEY or ""
os.environ["OPENAI_API_KEY"] = LLM_API_KEY or ""
if LLM_BASE_URL:
    os.environ["OPENAI_BASE_URL"] = LLM_BASE_URL

embeddings = download_hugging_face_embeddings()

index_name = "medicalbot"

rag_chain = None
retriever = None
llm = None
startup_error = None

if PINECONE_API_KEY and LLM_API_KEY and LLM_BASE_URL:
    try:
        docsearch = PineconeVectorStore.from_existing_index(
            index_name=index_name,
            embedding=embeddings,
        )
        retriever = docsearch.as_retriever(search_type="similarity", search_kwargs={"k": 4})
        llm = ChatOpenAI(
            api_key=LLM_API_KEY,
            base_url=LLM_BASE_URL,
            model=LLM_MODEL,
            temperature=0.1,
            max_tokens=500,
        )
    except Exception as exc:
        startup_error = str(exc)
        retriever = None
        llm = None


def clean_context(text):
    text = re.sub(r"\s+", " ", text or "")
    text = text.replace("\u00a0", " ")
    text = re.sub(r"\b\d{3,}\b", "", text)
    text = re.sub(r"\b(GALE|MERCK|PERIODICALS|REFERENCES|BIBLIOGRAPHY)\b.*", "", text, flags=re.IGNORECASE)
    text = re.sub(r"\b(?:vol|pp|p)\.?\s*\d+\b", "", text, flags=re.IGNORECASE)
    return text.strip()


def answer_with_rag(question):
    if not retriever or not llm:
        raise RuntimeError("RAG model is not initialized")

    documents = retriever.invoke(question)
    cleaned_context = []
    for document in documents:
        cleaned = clean_context(document.page_content)
        if cleaned:
            cleaned_context.append(cleaned)

    if not cleaned_context:
        raise RuntimeError("No relevant context found")

    context = "\n\n".join(cleaned_context[:3])

    prompt = [
        SystemMessage(content="You are a medical assistant. Use the retrieved context to answer the user question. Answer briefly in 2 to 3 sentences. Do not quote page numbers, citations, or bibliographic references. If the context is insufficient, say that you do not have enough information."),
        HumanMessage(content=f"Question: {question}\n\nContext:\n{context}"),
    ]
    response = llm.invoke(prompt)
    return response.content


def fallback_answer(message):
    if not message:
        return "Please enter a medical question."

    if not PINECONE_API_KEY:
        return "Pinecone is not configured, so I cannot retrieve medical context right now."

    try:
        docsearch = PineconeVectorStore.from_existing_index(
            index_name=index_name,
            embedding=embeddings,
        )
        documents = docsearch.similarity_search(message, k=3)
    except Exception:
        return startup_error or "I could not retrieve context for this question."

    if not documents:
        return "I could not find relevant information in the knowledge base."

    snippets = []
    for document in documents:
        snippet = clean_context(document.page_content)
        if snippet:
            snippets.append(snippet[:700])

    if not snippets:
        return "I could not find relevant information in the knowledge base."

    return " ".join(snippets)

@app.route("/")
def index():
    return render_template("chat.html")

@app.route("/get", methods=["GET", "POST"])
def chat():
    msg = request.form.get("msg", "")
    if not msg and request.is_json:
        payload = request.get_json(silent=True) or {}
        msg = payload.get("msg", "")

    if not msg:
        return jsonify({"answer": "Please enter a message."}), 400

    try:
        answer = answer_with_rag(msg)
        return jsonify({"answer": str(answer)})
    except Exception:
        return jsonify({"answer": fallback_answer(msg)})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080, debug=True)
