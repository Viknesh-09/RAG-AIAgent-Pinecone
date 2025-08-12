# 🤖 RAG AI Agent - Codebasics Bootcamp Assistant

A professional Retrieval-Augmented Generation (RAG) AI assistant built with Streamlit, Google Gemini, and Pinecone. This application provides an intelligent chatbot interface for answering questions about the Codebasics Data Analytics Bootcamp.

## ✨ Features

- **🎯 Intelligent Q&A**: Ask questions about the bootcamp curriculum, projects, and details
- **📚 Document Processing**: Upload and process PDF/text documents to expand the knowledge base
- **💬 Conversational Memory**: Maintains context across conversations
- **🎨 Professional UI**: Beautiful, responsive interface with Bootstrap styling
- **☁️ Cloud Ready**: Optimized for Streamlit Cloud deployment
- **🔒 Secure**: Environment-based configuration for API keys

## 🏗️ Architecture

The application follows a modular architecture with two main workflows:

### Workflow 1: Document Ingestion (Indexing)
1. **Document Loading**: Load PDF/text files
2. **Text Splitting**: Break documents into manageable chunks
3. **Embedding Generation**: Create vector representations using Google Gemini
4. **Vector Storage**: Store embeddings in Pinecone for retrieval

### Workflow 2: Conversational Agent (Querying)
1. **Query Processing**: Accept user questions
2. **Context Retrieval**: Find relevant information from Pinecone
3. **Response Generation**: Generate natural responses using Google Gemini
4. **Memory Management**: Maintain conversation history

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- Google Gemini API key
- Pinecone account and API key

### Local Setup

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd "RAG AI Agent Pinecone & Gemini"
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**
   ```bash
   cp .env.example .env
   # Edit .env with your API keys
   ```

4. **Prepare your data**
   - Place your PDF documents in the `data/` folder
   - Or use the web interface to upload documents

5. **Run the application**
   ```bash
   streamlit run src/app.py
   ```

### Streamlit Cloud Deployment

1. **Fork this repository** to your GitHub account

2. **Set up Streamlit Cloud**
   - Go to [share.streamlit.io](https://share.streamlit.io)
   - Connect your GitHub account
   - Deploy from your forked repository

3. **Configure secrets**
   - In Streamlit Cloud dashboard, go to your app settings
   - Add the following secrets:
     ```toml
     GOOGLE_API_KEY = "your_google_api_key"
     PINECONE_API_KEY = "your_pinecone_api_key"
     PINECONE_ENVIRONMENT = "your_pinecone_environment"
     PINECONE_INDEX_NAME = "your_index_name"
     ```

## 📁 Project Structure

```
RAG AI Agent Pinecone & Gemini/
├── src/
│   ├── app.py              # Main Streamlit application
│   ├── rag_agent.py        # RAG agent core logic
│   ├── ingest.py           # Document ingestion system
│   ├── config.py           # Configuration management
│   └── __init__.py
├── data/                   # Document storage
├── .streamlit/
│   ├── config.toml         # Streamlit configuration
│   └── secrets.toml.example # Secrets template
├── requirements.txt        # Python dependencies
├── .env.example           # Environment variables template
└── README.md              # This file
```

## 🔧 Configuration

### Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `GOOGLE_API_KEY` | Google Gemini API key | Yes |
| `PINECONE_API_KEY` | Pinecone API key | Yes |
| `PINECONE_ENVIRONMENT` | Pinecone environment | Yes |
| `PINECONE_INDEX_NAME` | Pinecone index name | Yes |
| `APP_TITLE` | Application title | No |
| `MAX_CHAT_HISTORY` | Max conversation history | No |
| `CHUNK_SIZE` | Document chunk size | No |
| `CHUNK_OVERLAP` | Chunk overlap size | No |

### Models Used

- **Embedding Model**: `models/text-embedding-004`
- **Chat Model**: `models/gemini-2.0-flash-thinking-exp-01-21`

## 🎯 Usage

### Chat Interface

1. **Start a conversation**: Type your question in the chat input
2. **View responses**: The AI will provide detailed answers with source references
3. **Continue chatting**: The system maintains conversation context
4. **Clear history**: Use the sidebar button to reset the conversation

### Document Management

1. **Upload documents**: Use the sidebar file uploader
2. **Process documents**: Click "Process Document" to add to knowledge base
3. **Supported formats**: PDF and TXT files
4. **Automatic indexing**: Documents are automatically processed and indexed

### Example Questions

- "What topics are covered in the bootcamp?"
- "How long is the course duration?"
- "What tools and technologies will I learn?"
- "What are the career opportunities after completion?"
- "What is the pricing for the bootcamp?"

## 🛠️ Development

### Running Tests

```bash
# Install test dependencies
pip install pytest pytest-cov

# Run tests
pytest tests/

# Run with coverage
pytest --cov=src tests/
```

### Code Style

```bash
# Install formatting tools
pip install black flake8

# Format code
black src/

# Check style
flake8 src/
```

## 📊 Monitoring and Logging

The application includes comprehensive logging for:
- Document ingestion progress
- Query processing
- Error handling
- Performance metrics

Logs are available in the Streamlit Cloud dashboard for deployed applications.

## 🔒 Security

- API keys are stored as environment variables
- No sensitive data is logged
- File uploads are processed securely
- Temporary files are cleaned up automatically

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Support

For support and questions:
- Create an issue in the GitHub repository
- Check the documentation
- Review the configuration guide

## 🙏 Acknowledgments

- **Codebasics** for the bootcamp content and inspiration
- **Google Gemini** for the powerful language model
- **Pinecone** for the vector database
- **Streamlit** for the amazing web framework
- **LangChain** for the RAG framework

---

**Built with ❤️ for the Codebasics community**
