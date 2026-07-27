<ins>Medical Chatbot<ins>

A sophisticated medical question-answering chatbot built with LangChain, OpenAI, and Pinecone. This application uses RAG (Retrieval-Augmented Generation) to provide accurate medical information based on a comprehensive medical knowledge base.



<ins>Prerequisites<ins>

Python 3.8+, OpenAI API key, Pinecone API key, Internet connection for model downloads


<ins>Installation<ins>

1. Clone the repository
   ```bash
   git clone <repository-url>
   cd Medical-Chatbot
   ```

2. Install dependencies
   ```bash
   pip install -r requirements.txt
   ```

3. Set up environment variables
   Create a `.env` file in the root directory:
   ```env
   PINECONE_API_KEY=your_pinecone_api_key
   OPENAI_API_KEY=your_openai_api_key
   ```

4. Set up Pinecone
   - Create a Pinecone account at [pinecone.io](https://pinecone.io)
   - Create an index named "medicalbot"
   - Copy your API key to the `.env` file

5. Set up OpenAI
   - Create an OpenAI account at [openai.com](https://openai.com)
   - Generate an API key
   - Add it to the `.env` file

<ins>Usage<ins>

1. **Start the application**
   ```bash
   python app.py
   ```

2. Access the chatbot
   - Open your browser and go to `http://localhost:8080`
   - Start asking medical questions!

3. Example queries
   - "What are the symptoms of diabetes?"
   - "How is hypertension treated?"
   - "What causes heart disease?"
   - "Explain the symptoms of asthma"



<ins>Customization<ins>
You can modify the following files to customize the chatbot:

- `src/prompt.py`: Change the system prompt for different response styles
- `app.py`: Adjust model parameters (temperature, max_tokens)
- `src/helper.py`: Modify chunk size and overlap for document processing
- `static/style.css`: Customize the chat interface appearance

<ins>Knowledge Base<ins>

The chatbot uses the **Gale Encyclopedia of Medicine** as its knowledge base, which contains comprehensive information about:
- Medical conditions and diseases
- Treatment options and procedures
- Symptoms and diagnosis
- Medications and their effects
- Medical terminology and definitions



<ins>Troubleshooting<ins>

Common Issues

1. Import Errors
   ```bash
   pip install --upgrade sentence-transformers huggingface_hub
   ```

2. API Key Issues
   - Ensure your `.env` file is in the root directory
   - Verify API keys are correct and have sufficient credits

3. Pinecone Index Issues
   - Make sure the index name is "medicalbot"
   - Ensure the index is properly configured

4. Memory Issues
   - The PDF file is large (56MB), ensure sufficient RAM
   - Consider reducing chunk size in `src/helper.py`



<ins>Disclaimer<ins>

This chatbot is for educational and informational purposes only. It should not be used as a substitute for professional medical advice, diagnosis, or treatment. Always consult with qualified healthcare professionals for medical concerns.



<ins>Note<ins>

This is a research project and should not be used in production without proper medical validation and compliance with healthcare regulations.
