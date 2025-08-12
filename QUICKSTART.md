# ⚡ Quick Start Guide

Get your RAG AI Agent up and running in 5 minutes!

## 🚀 Option 1: Local Development

### Step 1: Clone and Setup
```bash
# Clone the repository
git clone <your-repo-url>
cd "RAG AI Agent Pinecone & Gemini"

# Run setup script
python setup.py
```

### Step 2: Configure API Keys
Edit the `.env` file with your API keys:
```env
GOOGLE_API_KEY=your_google_api_key_here
PINECONE_API_KEY=your_pinecone_api_key_here
PINECONE_ENVIRONMENT=your_pinecone_environment
PINECONE_INDEX_NAME=codebasics-rag-index
```

### Step 3: Create Pinecone Index
1. Go to [Pinecone Console](https://app.pinecone.io/)
2. Create new index:
   - Name: `codebasics-rag-index`
   - Dimensions: `768`
   - Metric: `cosine`

### Step 4: Run the App
```bash
streamlit run src/app.py
```

## ☁️ Option 2: Streamlit Cloud (Recommended)

### Step 1: Fork Repository
1. Fork this repository to your GitHub account
2. Make sure all files are included

### Step 2: Deploy to Streamlit Cloud
1. Go to [share.streamlit.io](https://share.streamlit.io)
2. Connect your GitHub account
3. Select your forked repository
4. Set main file: `src/app.py`
5. Click "Deploy"

### Step 3: Add Secrets
In Streamlit Cloud dashboard, add these secrets:
```toml
GOOGLE_API_KEY = "your_api_key"
PINECONE_API_KEY = "your_api_key"
PINECONE_ENVIRONMENT = "your_environment"
PINECONE_INDEX_NAME = "codebasics-rag-index"
```

## 🎯 Getting API Keys

### Google Gemini API Key
1. Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Click "Create API Key"
3. Copy the generated key

### Pinecone API Key
1. Sign up at [Pinecone](https://www.pinecone.io/)
2. Go to API Keys section
3. Copy your API key and environment

## 📚 First Steps

### 1. Upload Documents
- Use the sidebar to upload PDF or text files
- The system will automatically process and index them

### 2. Start Chatting
Ask questions like:
- "What is covered in the bootcamp?"
- "How long is the course?"
- "What tools will I learn?"

### 3. Explore Features
- View source documents for each answer
- Clear chat history when needed
- Upload multiple documents

## 🆘 Need Help?

- Check the [README.md](README.md) for detailed documentation
- See [DEPLOYMENT.md](DEPLOYMENT.md) for deployment issues
- Run `python test_system.py` to validate your setup

## 🎉 You're Ready!

Your RAG AI Agent is now ready to answer questions about your documents. Enjoy exploring the power of AI-assisted information retrieval!
