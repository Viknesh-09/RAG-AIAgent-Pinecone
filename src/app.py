"""
Professional Streamlit Frontend for RAG AI Agent
A beautiful, responsive web interface for the Codebasics Bootcamp AI Assistant
"""

import streamlit as st
import logging
from pathlib import Path
from typing import Optional
import time
import io

# Custom imports
from config import config
from rag_agent import create_rag_agent, StreamlitCallbackHandler
from ingest import DocumentIngester

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Page configuration
st.set_page_config(
    page_title=config.APP_TITLE,
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for professional styling
def load_custom_css():
    """Load custom CSS for professional styling"""
    st.markdown("""
    <style>
    /* Import Bootstrap and custom fonts */
    @import url('https://cdn.jsdelivr.net/npm/bootstrap@5.1.3/dist/css/bootstrap.min.css');
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

    /* Global styles */
    .main {
        font-family: 'Inter', sans-serif;
    }

    /* Header styling */
    .header-container {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 10px;
        margin-bottom: 2rem;
        color: white;
        text-align: center;
    }

    .header-title {
        font-size: 2.5rem;
        font-weight: 700;
        margin-bottom: 0.5rem;
    }

    .header-subtitle {
        font-size: 1.2rem;
        font-weight: 300;
        opacity: 0.9;
    }

    /* Chat container styling */
    .chat-container {
        background: #f8f9fa;
        border-radius: 10px;
        padding: 1.5rem;
        margin-bottom: 1rem;
        border: 1px solid #e9ecef;
    }

    /* Message styling */
    .user-message {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 1rem;
        border-radius: 15px 15px 5px 15px;
        margin: 0.5rem 0;
        margin-left: 20%;
    }

    .bot-message {
        background: white;
        color: #333;
        padding: 1rem;
        border-radius: 15px 15px 15px 5px;
        margin: 0.5rem 0;
        margin-right: 20%;
        border: 1px solid #e9ecef;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }

    /* Sidebar styling */
    .sidebar-content {
        background: #f8f9fa;
        padding: 1rem;
        border-radius: 10px;
        margin-bottom: 1rem;
    }

    /* Button styling */
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 25px;
        padding: 0.5rem 2rem;
        font-weight: 500;
        transition: all 0.3s ease;
    }

    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 8px rgba(0,0,0,0.2);
    }

    /* Input styling */
    .stTextInput > div > div > input {
        border-radius: 25px;
        border: 2px solid #e9ecef;
        padding: 0.75rem 1rem;
    }

    .stTextInput > div > div > input:focus {
        border-color: #667eea;
        box-shadow: 0 0 0 0.2rem rgba(102, 126, 234, 0.25);
    }

    /* File uploader styling */
    .stFileUploader > div {
        border: 2px dashed #667eea;
        border-radius: 10px;
        padding: 2rem;
        text-align: center;
        background: #f8f9fa;
    }

    /* Success/Error message styling */
    .success-message {
        background: #d4edda;
        color: #155724;
        padding: 1rem;
        border-radius: 10px;
        border: 1px solid #c3e6cb;
        margin: 1rem 0;
    }

    .error-message {
        background: #f8d7da;
        color: #721c24;
        padding: 1rem;
        border-radius: 10px;
        border: 1px solid #f5c6cb;
        margin: 1rem 0;
    }

    /* Source documents styling */
    .source-doc {
        background: #e9ecef;
        padding: 0.75rem;
        border-radius: 8px;
        margin: 0.5rem 0;
        border-left: 4px solid #667eea;
    }

    /* Loading animation */
    .loading-spinner {
        display: inline-block;
        width: 20px;
        height: 20px;
        border: 3px solid #f3f3f3;
        border-top: 3px solid #667eea;
        border-radius: 50%;
        animation: spin 1s linear infinite;
    }

    @keyframes spin {
        0% { transform: rotate(0deg); }
        100% { transform: rotate(360deg); }
    }

    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    </style>
    """, unsafe_allow_html=True)


def initialize_session_state():
    """Initialize Streamlit session state variables"""
    if "rag_agent" not in st.session_state:
        st.session_state.rag_agent = None

    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

    if "documents_uploaded" not in st.session_state:
        st.session_state.documents_uploaded = False

    if "agent_initialized" not in st.session_state:
        st.session_state.agent_initialized = False


def check_configuration():
    """Check if the application is properly configured"""
    if not config.validate_config():
        missing_keys = config.get_missing_keys()
        st.error(f"""
        ⚠️ **Configuration Error**

        Missing required environment variables: {', '.join(missing_keys)}

        Please set up your `.env` file with the following variables:
        - GOOGLE_API_KEY: Your Google Gemini API key
        - PINECONE_API_KEY: Your Pinecone API key
        - PINECONE_ENVIRONMENT: Your Pinecone environment
        - PINECONE_INDEX_NAME: Your Pinecone index name
        """)
        return False
    return True


def render_header():
    """Render the application header"""
    st.markdown(f"""
    <div class="header-container">
        <div class="header-title">🤖 {config.APP_TITLE}</div>
        <div class="header-subtitle">{config.APP_DESCRIPTION}</div>
    </div>
    """, unsafe_allow_html=True)


def render_sidebar():
    """Render the sidebar with controls and information"""
    with st.sidebar:
        st.markdown('<div class="sidebar-content">', unsafe_allow_html=True)

        st.markdown("### 🎯 **Quick Actions**")

        # Clear chat history
        if st.button("🗑️ Clear Chat History", key="clear_chat"):
            st.session_state.chat_history = []
            if st.session_state.rag_agent:
                st.session_state.rag_agent.clear_history()
            st.success("Chat history cleared!")
            st.rerun()

        # Initialize/Reinitialize agent
        if st.button("🔄 Reinitialize Agent", key="reinit_agent"):
            try:
                st.session_state.rag_agent = create_rag_agent()
                st.session_state.agent_initialized = True
                st.success("Agent reinitialized successfully!")
            except Exception as e:
                st.error(f"Failed to initialize agent: {e}")

        st.markdown("---")

        # Document upload section
        st.markdown("### 📄 **Document Management**")

        uploaded_file = st.file_uploader(
            "Upload a document",
            type=['pdf', 'txt'],
            help="Upload PDF or text files to add to the knowledge base"
        )

        if uploaded_file is not None:
            if st.button("📤 Process Document", key="process_doc"):
                process_uploaded_document(uploaded_file)

        st.markdown("---")

        # System information
        st.markdown("### ℹ️ **System Info**")
        st.markdown(f"""
        **Model**: {config.CHAT_MODEL.split('/')[-1]}
        **Embedding**: {config.EMBEDDING_MODEL.split('/')[-1]}
        **Index**: {config.PINECONE_INDEX_NAME}
        **Max History**: {config.MAX_CHAT_HISTORY} messages
        """)

        # Agent status
        agent_status = "✅ Ready" if st.session_state.agent_initialized else "❌ Not Initialized"
        st.markdown(f"**Agent Status**: {agent_status}")

        st.markdown('</div>', unsafe_allow_html=True)


def process_uploaded_document(uploaded_file):
    """Process an uploaded document"""
    try:
        with st.spinner("Processing document..."):
            # Save uploaded file temporarily
            temp_path = Path(config.DATA_DIR) / uploaded_file.name
            temp_path.parent.mkdir(exist_ok=True)

            with open(temp_path, "wb") as f:
                f.write(uploaded_file.getbuffer())

            # Initialize document ingester
            ingester = DocumentIngester()

            # Create progress bar
            progress_bar = st.progress(0)
            status_text = st.empty()

            def progress_callback(message, progress):
                progress_bar.progress(progress)
                status_text.text(message)

            # Process document
            vector_store = ingester.ingest_document(
                temp_path,
                progress_callback=progress_callback
            )

            # Clean up temporary file
            temp_path.unlink()

            # Update session state
            st.session_state.documents_uploaded = True

            # Reinitialize agent to include new documents
            if st.session_state.rag_agent:
                st.session_state.rag_agent = create_rag_agent()

            st.success(f"✅ Document '{uploaded_file.name}' processed successfully!")

    except Exception as e:
        st.error(f"❌ Failed to process document: {e}")
        logger.error(f"Document processing failed: {e}")


def render_chat_interface():
    """Render the main chat interface"""
    st.markdown("### 💬 **Chat with the AI Assistant**")

    # Display chat history
    chat_container = st.container()

    with chat_container:
        for i, message in enumerate(st.session_state.chat_history):
            if message["role"] == "user":
                st.markdown(f"""
                <div class="user-message">
                    <strong>You:</strong> {message["content"]}
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                <div class="bot-message">
                    <strong>🤖 Assistant:</strong> {message["content"]}
                </div>
                """, unsafe_allow_html=True)

                # Show source documents if available
                if "sources" in message and message["sources"]:
                    with st.expander("📚 Source Documents", expanded=False):
                        for j, source in enumerate(message["sources"]):
                            st.markdown(f"""
                            <div class="source-doc">
                                <strong>Source {j+1}:</strong><br>
                                {source.page_content[:200]}...
                            </div>
                            """, unsafe_allow_html=True)

    # Chat input
    user_input = st.text_input(
        "Ask me anything about the Codebasics Bootcamp:",
        placeholder="e.g., What topics are covered in the bootcamp?",
        key="user_input"
    )

    col1, col2 = st.columns([1, 5])

    with col1:
        send_button = st.button("📤 Send", key="send_message")

    # Process user input
    if send_button and user_input.strip():
        if not st.session_state.agent_initialized:
            st.error("❌ Please initialize the agent first using the sidebar.")
            return

        # Add user message to history
        st.session_state.chat_history.append({
            "role": "user",
            "content": user_input
        })

        # Get response from agent
        with st.spinner("🤔 Thinking..."):
            try:
                response = st.session_state.rag_agent.get_response(user_input)

                # Add assistant response to history
                st.session_state.chat_history.append({
                    "role": "assistant",
                    "content": response["answer"],
                    "sources": response.get("source_documents", [])
                })

                # Clear input and rerun
                st.rerun()

            except Exception as e:
                st.error(f"❌ Error generating response: {e}")
                logger.error(f"Response generation failed: {e}")


def main():
    """Main application function"""
    # Load custom CSS
    load_custom_css()

    # Initialize session state
    initialize_session_state()

    # Check configuration
    if not check_configuration():
        return

    # Render header
    render_header()

    # Initialize RAG agent if not already done
    if not st.session_state.agent_initialized:
        try:
            with st.spinner("🚀 Initializing AI Agent..."):
                st.session_state.rag_agent = create_rag_agent()
                st.session_state.agent_initialized = True
            st.success("✅ AI Agent initialized successfully!")
        except Exception as e:
            st.error(f"❌ Failed to initialize AI Agent: {e}")
            logger.error(f"Agent initialization failed: {e}")
            return

    # Create layout
    col1, col2 = st.columns([3, 1])

    with col1:
        render_chat_interface()

    with col2:
        render_sidebar()

    # Welcome message
    if not st.session_state.chat_history:
        st.markdown("""
        <div class="chat-container">
            <h4>👋 Welcome to the Codebasics Bootcamp AI Assistant!</h4>
            <p>I'm here to help you learn about the Codebasics Data Analytics Bootcamp. You can ask me about:</p>
            <ul>
                <li>📚 Course curriculum and topics</li>
                <li>🎯 Learning objectives and outcomes</li>
                <li>💼 Career opportunities and job prospects</li>
                <li>🛠️ Tools and technologies covered</li>
                <li>📅 Course duration and schedule</li>
                <li>💰 Pricing and enrollment details</li>
            </ul>
            <p><strong>Get started by asking a question below!</strong></p>
        </div>
        """, unsafe_allow_html=True)


if __name__ == "__main__":
    main()