Medical Chatbot

A medical question-answering chatbot built with Flask, LangChain, Pinecone, and an OpenAI-compatible LLM backend. The app uses retrieval-augmented generation (RAG) so answers are grounded in a medical knowledge base rather than generated freely.

Prerequisites

Python 3.10+, Pinecone API key, Krutrim Cloud API key and OpenAI-compatible base URL, internet access for model and embedding downloads.

Installation

1. Clone the repository
   ```bash
   git clone <repository-url>
   cd Medical-Chatbot
   ```

2. Create and activate a virtual environment
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. Install dependencies
   ```bash
   pip install -r requirements.txt
   ```

4. Set up environment variables
   Create a `.env` file in the project root:
   ```env
   PINECONE_API_KEY=your_pinecone_api_key
   KRUTIM_API_KEY=your_krutim_api_key
   KRUTIM_BASE_URL=your_krutim_openai_compatible_base_url
   KRUTIM_MODEL=openai/gpt-oss-20b
   ```

5. Set up Pinecone
   - Create a Pinecone account at pinecone.io
   - Create an index named `medicalbot`
   - Add your API key to `.env`

6. Set up Krutrim Cloud
   - Create a Krutim Cloud account and generate an API key
   - Use the OpenAI-compatible base URL provided by Krutim Cloud
   - Set the model name to `openai/gpt-oss-20b`

Usage

1. Start the application
   ```bash
   python app.py
   ```

2. Open the chatbot
   - Visit `http://localhost:8080`
   - Enter a medical question and receive a response grounded in the retrieved knowledge base

Example queries

- What are the symptoms of typhoid fever?
- How is hypertension treated?
- What causes heart disease?
- Explain the symptoms of asthma

Project structure

- `app.py`: Flask app, RAG request handling, and LLM integration
- `src/helper.py`: PDF loading, text splitting, and embedding setup
- `src/prompt.py`: System prompt used for medical answers
- `templates/chat.html`: Chat UI
- `static/style.css`: Chat interface styling

Notes

- The app uses Pinecone for vector search and retrieval.
- If the LLM backend is unavailable, the app falls back to returning retrieved context snippets.
- This project is for educational and informational purposes only and is not a substitute for professional medical advice.
