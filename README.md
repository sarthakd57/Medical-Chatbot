# Medical Chatbot

A sophisticated medical question-answering chatbot built with LangChain, OpenAI, and Pinecone. This application uses RAG (Retrieval-Augmented Generation) to provide accurate medical information based on a comprehensive medical knowledge base.

## 🏥 Features

- **Medical Knowledge Base**: Powered by the Gale Encyclopedia of Medicine
- **RAG Architecture**: Retrieval-Augmented Generation for accurate responses
- **Vector Search**: Pinecone vector database for semantic search
- **Modern UI**: Clean, responsive chat interface
- **Real-time Responses**: Instant medical information retrieval
- **Context-Aware**: Provides relevant medical context for each query

## 🏗️ Architecture

```
Medical-Chatbot/
├── app.py                 # Main Flask application
├── src/
│   ├── helper.py         # Utility functions for PDF processing and embeddings
│   └── prompt.py         # System prompts and chat templates
├── templates/
│   └── chat.html         # Chat interface template
├── static/
│   └── style.css         # Styling for the chat interface
├── data/
│   └── gale book.pdf     # Medical knowledge base (Gale Encyclopedia)
├── research/
│   └── trials.ipynb      # Development and testing notebook
├── requirements.txt      # Python dependencies
└── setup.py             # Package configuration
```

## 🚀 Technology Stack

- **Backend**: Flask (Python web framework)
- **AI/ML**: 
  - LangChain (RAG framework)
  - OpenAI GPT (Language model)
  - Sentence Transformers (Embeddings)
- **Vector Database**: Pinecone
- **Document Processing**: PyPDF2, LangChain document loaders
- **Frontend**: HTML, CSS, JavaScript
- **Styling**: Custom CSS with Poppins font

## 📋 Prerequisites

- Python 3.8+
- OpenAI API key
- Pinecone API key
- Internet connection for model downloads

## 🛠️ Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd Medical-Chatbot
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**
   Create a `.env` file in the root directory:
   ```env
   PINECONE_API_KEY=your_pinecone_api_key
   OPENAI_API_KEY=your_openai_api_key
   ```

4. **Set up Pinecone**
   - Create a Pinecone account at [pinecone.io](https://pinecone.io)
   - Create an index named "medicalbot"
   - Copy your API key to the `.env` file

5. **Set up OpenAI**
   - Create an OpenAI account at [openai.com](https://openai.com)
   - Generate an API key
   - Add it to the `.env` file

## 🚀 Usage

1. **Start the application**
   ```bash
   python app.py
   ```

2. **Access the chatbot**
   - Open your browser and go to `http://localhost:8080`
   - Start asking medical questions!

3. **Example queries**
   - "What are the symptoms of diabetes?"
   - "How is hypertension treated?"
   - "What causes heart disease?"
   - "Explain the symptoms of asthma"

## 🔧 Configuration

### Model Settings
- **Embedding Model**: `sentence-transformers/all-MiniLM-L6-v2`
- **Language Model**: OpenAI GPT (temperature: 0.4, max_tokens: 500)
- **Chunk Size**: 500 characters with 20 character overlap
- **Retrieval**: Top 3 most similar documents

### Customization
You can modify the following files to customize the chatbot:

- `src/prompt.py`: Change the system prompt for different response styles
- `app.py`: Adjust model parameters (temperature, max_tokens)
- `src/helper.py`: Modify chunk size and overlap for document processing
- `static/style.css`: Customize the chat interface appearance

## 📚 Knowledge Base

The chatbot uses the **Gale Encyclopedia of Medicine** as its knowledge base, which contains comprehensive information about:
- Medical conditions and diseases
- Treatment options and procedures
- Symptoms and diagnosis
- Medications and their effects
- Medical terminology and definitions

## 🔍 How It Works

1. **Document Processing**: The PDF is loaded and split into manageable chunks
2. **Embedding Generation**: Each chunk is converted to vector embeddings
3. **Vector Storage**: Embeddings are stored in Pinecone for fast retrieval
4. **Query Processing**: User questions are converted to embeddings
5. **Similarity Search**: Most relevant document chunks are retrieved
6. **Response Generation**: OpenAI generates answers based on retrieved context
7. **Response Delivery**: Answers are returned to the user interface

## 🐛 Troubleshooting

### Common Issues

1. **Import Errors**
   ```bash
   pip install --upgrade sentence-transformers huggingface_hub
   ```

2. **API Key Issues**
   - Ensure your `.env` file is in the root directory
   - Verify API keys are correct and have sufficient credits

3. **Pinecone Index Issues**
   - Make sure the index name is "medicalbot"
   - Ensure the index is properly configured

4. **Memory Issues**
   - The PDF file is large (56MB), ensure sufficient RAM
   - Consider reducing chunk size in `src/helper.py`

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👨‍💻 Author

**Sarthak Das**
- Email: sarthakd688@gmail.com
- GitHub: [@sarthakdas](https://github.com/sarthakdas)

## 🙏 Acknowledgments

- **Gale Encyclopedia of Medicine** for the comprehensive medical knowledge base
- **LangChain** for the RAG framework
- **OpenAI** for the language model
- **Pinecone** for vector database services
- **Hugging Face** for the sentence transformer models

## ⚠️ Disclaimer

This chatbot is for educational and informational purposes only. It should not be used as a substitute for professional medical advice, diagnosis, or treatment. Always consult with qualified healthcare professionals for medical concerns.

---

**Note**: This is a research project and should not be used in production without proper medical validation and compliance with healthcare regulations.
