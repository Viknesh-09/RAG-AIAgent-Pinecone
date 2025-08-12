# 🚀 Deployment Guide - Streamlit Cloud

This guide will help you deploy your RAG AI Agent to Streamlit Cloud for free hosting.

## 📋 Prerequisites

Before deploying, make sure you have:

1. **GitHub Account**: Your code should be in a GitHub repository
2. **Google Gemini API Key**: Get from [Google AI Studio](https://makersuite.google.com/app/apikey)
3. **Pinecone Account**: Sign up at [Pinecone](https://www.pinecone.io/)
4. **Pinecone Index**: Create an index with 768 dimensions

## 🔧 Pre-Deployment Setup

### 1. Create Pinecone Index

1. Log in to your Pinecone console
2. Click "Create Index"
3. Configure your index:
   - **Name**: `codebasics-rag-index` (or your preferred name)
   - **Dimensions**: `768`
   - **Metric**: `cosine`
   - **Environment**: Choose your preferred region

### 2. Prepare Your Repository

Make sure your GitHub repository contains:
- All source code files
- `requirements.txt`
- `packages.txt` (for system dependencies)
- `.streamlit/config.toml`
- Sample data in `data/` folder

**Important**: Do NOT commit your `.env` file or any files containing API keys!

## 🌐 Streamlit Cloud Deployment

### Step 1: Access Streamlit Cloud

1. Go to [share.streamlit.io](https://share.streamlit.io)
2. Sign in with your GitHub account
3. Authorize Streamlit to access your repositories

### Step 2: Deploy Your App

1. Click "New app"
2. Select your repository
3. Choose the branch (usually `main` or `master`)
4. Set the main file path: `src/app.py`
5. Click "Deploy!"

### Step 3: Configure Secrets

1. Go to your app's dashboard
2. Click on "Settings" → "Secrets"
3. Add the following secrets:

```toml
# API Keys
GOOGLE_API_KEY = "your_google_api_key_here"
PINECONE_API_KEY = "your_pinecone_api_key_here"

# Pinecone Configuration
PINECONE_ENVIRONMENT = "your_pinecone_environment"
PINECONE_INDEX_NAME = "codebasics-rag-index"

# Application Configuration (optional)
APP_TITLE = "RAG AI Agent - Codebasics Bootcamp Assistant"
APP_DESCRIPTION = "AI-powered assistant for Codebasics Bootcamp information"
MAX_CHAT_HISTORY = "10"
CHUNK_SIZE = "1000"
CHUNK_OVERLAP = "200"
EMBEDDING_DIMENSION = "768"
```

### Step 4: Verify Deployment

1. Wait for the app to build and deploy (usually 2-5 minutes)
2. Check the deployment logs for any errors
3. Test the application functionality
4. Upload a document and ask questions

## 🔍 Troubleshooting

### Common Issues and Solutions

#### 1. Import Errors
**Problem**: Module not found errors
**Solution**: 
- Check `requirements.txt` for missing dependencies
- Ensure all imports use relative paths correctly

#### 2. API Key Issues
**Problem**: Authentication errors
**Solution**:
- Verify API keys are correctly set in Streamlit secrets
- Check that keys have proper permissions
- Ensure no extra spaces or characters in keys

#### 3. Pinecone Connection Issues
**Problem**: Cannot connect to Pinecone
**Solution**:
- Verify Pinecone environment and index name
- Check that index has 768 dimensions
- Ensure Pinecone API key has proper permissions

#### 4. Memory Issues
**Problem**: App crashes due to memory limits
**Solution**:
- Reduce chunk size in configuration
- Limit document upload size
- Optimize vector storage

#### 5. Slow Performance
**Problem**: App is slow to respond
**Solution**:
- Use smaller embedding models if available
- Reduce number of retrieved documents
- Implement caching for repeated queries

### Debugging Steps

1. **Check Logs**: View deployment logs in Streamlit Cloud dashboard
2. **Test Locally**: Ensure app works locally before deploying
3. **Validate Config**: Use the test script to check configuration
4. **Monitor Resources**: Check memory and CPU usage

## 📊 Monitoring and Maintenance

### Performance Monitoring

1. **Response Times**: Monitor how quickly the app responds
2. **Error Rates**: Track any errors or crashes
3. **Usage Patterns**: Understand how users interact with the app

### Regular Maintenance

1. **Update Dependencies**: Keep packages up to date
2. **Monitor API Usage**: Track Google Gemini and Pinecone usage
3. **Backup Data**: Regularly backup your Pinecone index
4. **Security Updates**: Update API keys if compromised

## 🔒 Security Best Practices

### API Key Management

1. **Never Commit Keys**: Use Streamlit secrets, not environment files
2. **Rotate Keys**: Regularly update API keys
3. **Limit Permissions**: Use keys with minimal required permissions
4. **Monitor Usage**: Track API usage for unusual activity

### Data Protection

1. **Sanitize Uploads**: Validate uploaded documents
2. **Limit File Sizes**: Prevent large file uploads
3. **User Input Validation**: Sanitize user queries
4. **Rate Limiting**: Implement usage limits if needed

## 💰 Cost Management

### Free Tier Limits

**Streamlit Cloud**:
- Free hosting for public repositories
- Limited resources (1 GB RAM, 1 CPU core)
- Community support only

**Google Gemini**:
- Free tier with usage limits
- Monitor usage in Google Cloud Console

**Pinecone**:
- Free tier with 1 index and limited storage
- Monitor usage in Pinecone console

### Cost Optimization Tips

1. **Efficient Chunking**: Optimize document chunking to reduce storage
2. **Smart Caching**: Cache frequent queries to reduce API calls
3. **Batch Processing**: Process multiple documents together
4. **Monitor Usage**: Set up alerts for usage thresholds

## 🚀 Advanced Deployment Options

### Custom Domain

1. Upgrade to Streamlit Cloud Pro
2. Configure custom domain in settings
3. Set up SSL certificate

### Scaling Options

1. **Horizontal Scaling**: Deploy multiple instances
2. **Load Balancing**: Distribute traffic across instances
3. **CDN Integration**: Use CDN for static assets
4. **Database Optimization**: Optimize Pinecone queries

## 📞 Support and Resources

### Getting Help

1. **Streamlit Community**: [discuss.streamlit.io](https://discuss.streamlit.io)
2. **Documentation**: [docs.streamlit.io](https://docs.streamlit.io)
3. **GitHub Issues**: Report bugs in your repository
4. **Stack Overflow**: Tag questions with `streamlit`

### Useful Links

- [Streamlit Cloud Documentation](https://docs.streamlit.io/streamlit-cloud)
- [Google Gemini API Documentation](https://ai.google.dev/docs)
- [Pinecone Documentation](https://docs.pinecone.io/)
- [LangChain Documentation](https://python.langchain.com/)

---

**Happy Deploying! 🎉**

Your RAG AI Agent is now ready to serve users worldwide through Streamlit Cloud!
