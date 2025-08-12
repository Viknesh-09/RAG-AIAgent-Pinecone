"""
RAG Agent Core - Conversational AI with Memory and Context
This module implements the main RAG agent with conversation memory,
context handling, and query processing using Google Gemini and Pinecone.
"""

import logging
from typing import List, Dict, Any, Optional, Tuple
from datetime import datetime

from langchain_google_genai import GoogleGenerativeAIEmbeddings, ChatGoogleGenerativeAI
from langchain_pinecone import PineconeVectorStore
from langchain.memory import ConversationBufferWindowMemory
from langchain.schema import Document, BaseMessage, HumanMessage, AIMessage
from langchain.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain.chains import ConversationalRetrievalChain
from langchain.callbacks.base import BaseCallbackHandler

from config import config

# Set up logging
logger = logging.getLogger(__name__)

class StreamlitCallbackHandler(BaseCallbackHandler):
    """Custom callback handler for Streamlit integration"""
    
    def __init__(self, container=None):
        self.container = container
        self.text = ""
    
    def on_llm_new_token(self, token: str, **kwargs) -> None:
        """Handle new token from LLM"""
        self.text += token
        if self.container:
            self.container.markdown(self.text)

class RAGAgent:
    """Main RAG Agent with conversation memory and context handling"""
    
    def __init__(self, namespace: Optional[str] = None):
        """Initialize the RAG Agent"""
        self.namespace = namespace
        self.embeddings = None
        self.vector_store = None
        self.llm = None
        self.memory = None
        self.conversation_chain = None
        self.chat_history = []
        
        self._setup_components()
    
    def _setup_components(self):
        """Set up all RAG components"""
        try:
            # Initialize embeddings
            self.embeddings = GoogleGenerativeAIEmbeddings(
                model=config.EMBEDDING_MODEL,
                google_api_key=config.GOOGLE_API_KEY
            )
            
            # Initialize vector store
            self.vector_store = PineconeVectorStore(
                index_name=config.PINECONE_INDEX_NAME,
                embedding=self.embeddings,
                namespace=self.namespace
            )
            
            # Initialize LLM
            self.llm = ChatGoogleGenerativeAI(
                model=config.CHAT_MODEL,
                google_api_key=config.GOOGLE_API_KEY,
                temperature=0.7,
                streaming=True
            )
            
            # Initialize memory
            self.memory = ConversationBufferWindowMemory(
                k=config.MAX_CHAT_HISTORY,
                memory_key="chat_history",
                return_messages=True,
                output_key="answer"
            )
            
            # Set up conversation chain
            self._setup_conversation_chain()
            
            logger.info("RAG Agent components initialized successfully")
            
        except Exception as e:
            logger.error(f"Failed to initialize RAG Agent: {e}")
            raise
    
    def _setup_conversation_chain(self):
        """Set up the conversational retrieval chain"""
        # Create custom prompt template
        system_template = """You are a helpful AI assistant for the Codebasics Data Analytics Bootcamp. 
        You have access to information about the bootcamp curriculum, projects, and details.
        
        Use the following context to answer questions about the bootcamp:
        {context}
        
        Guidelines:
        1. Always be helpful, friendly, and professional
        2. If you don't know something, say so honestly
        3. Provide specific details when available
        4. Encourage users to join the bootcamp when appropriate
        5. If asked about topics not related to the bootcamp, politely redirect to bootcamp-related topics
        
        Current conversation:
        {chat_history}
        
        Human: {question}
        Assistant: """
        
        prompt = ChatPromptTemplate.from_messages([
            ("system", system_template),
            MessagesPlaceholder(variable_name="chat_history"),
            ("human", "{question}")
        ])
        
        # Create retrieval chain
        self.conversation_chain = ConversationalRetrievalChain.from_llm(
            llm=self.llm,
            retriever=self.vector_store.as_retriever(
                search_type="similarity",
                search_kwargs={"k": 4}
            ),
            memory=self.memory,
            return_source_documents=True,
            verbose=True,
            combine_docs_chain_kwargs={"prompt": prompt}
        )
    
    def get_response(self, question: str, callback_handler=None) -> Dict[str, Any]:
        """Get response from the RAG agent"""
        try:
            # Add callback handler if provided
            callbacks = [callback_handler] if callback_handler else []
            
            # Get response from conversation chain
            result = self.conversation_chain({
                "question": question,
                "chat_history": self.chat_history
            }, callbacks=callbacks)
            
            # Update chat history
            self.chat_history.append(HumanMessage(content=question))
            self.chat_history.append(AIMessage(content=result["answer"]))
            
            # Keep chat history within limits
            if len(self.chat_history) > config.MAX_CHAT_HISTORY * 2:
                self.chat_history = self.chat_history[-config.MAX_CHAT_HISTORY * 2:]
            
            # Prepare response
            response = {
                "answer": result["answer"],
                "source_documents": result.get("source_documents", []),
                "timestamp": datetime.now().isoformat()
            }
            
            logger.info(f"Generated response for question: {question[:50]}...")
            return response
            
        except Exception as e:
            logger.error(f"Failed to generate response: {e}")
            error_response = {
                "answer": "I apologize, but I encountered an error while processing your question. Please try again.",
                "source_documents": [],
                "timestamp": datetime.now().isoformat(),
                "error": str(e)
            }
            return error_response
    
    def get_chat_history(self) -> List[Dict[str, str]]:
        """Get formatted chat history"""
        formatted_history = []
        
        for i in range(0, len(self.chat_history), 2):
            if i + 1 < len(self.chat_history):
                human_msg = self.chat_history[i]
                ai_msg = self.chat_history[i + 1]
                
                formatted_history.append({
                    "human": human_msg.content,
                    "ai": ai_msg.content,
                    "timestamp": datetime.now().isoformat()
                })
        
        return formatted_history
    
    def clear_history(self):
        """Clear conversation history"""
        self.chat_history = []
        self.memory.clear()
        logger.info("Chat history cleared")
    
    def add_documents(self, documents: List[Document]):
        """Add new documents to the vector store"""
        try:
            self.vector_store.add_documents(documents)
            logger.info(f"Added {len(documents)} documents to vector store")
        except Exception as e:
            logger.error(f"Failed to add documents: {e}")
            raise
    
    def search_similar_documents(self, query: str, k: int = 4) -> List[Document]:
        """Search for similar documents"""
        try:
            docs = self.vector_store.similarity_search(query, k=k)
            logger.info(f"Found {len(docs)} similar documents for query: {query[:50]}...")
            return docs
        except Exception as e:
            logger.error(f"Failed to search documents: {e}")
            return []


def create_rag_agent(namespace: Optional[str] = None) -> RAGAgent:
    """Factory function to create a RAG agent"""
    # Validate configuration
    if not config.validate_config():
        missing_keys = config.get_missing_keys()
        raise ValueError(f"Missing required configuration: {missing_keys}")
    
    return RAGAgent(namespace=namespace)
