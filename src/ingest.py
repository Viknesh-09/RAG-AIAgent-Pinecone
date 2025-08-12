"""
Enhanced Document Ingestion System for RAG AI Agent
This script processes documents, creates embeddings, and stores them in Pinecone.
Supports multiple document types with progress tracking and error handling.
"""

import os
import sys
import logging
from pathlib import Path
from typing import List, Optional, Union
import streamlit as st

from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_pinecone import PineconeVectorStore
from langchain.schema import Document

from config import config

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class DocumentIngester:
    """Enhanced document ingestion system with support for multiple file types"""

    def __init__(self):
        """Initialize the document ingester"""
        self.embeddings = None
        self.vector_store = None
        self._setup_embeddings()

    def _setup_embeddings(self):
        """Set up the embedding model"""
        try:
            self.embeddings = GoogleGenerativeAIEmbeddings(
                model=config.EMBEDDING_MODEL,
                google_api_key=config.GOOGLE_API_KEY
            )
            logger.info("Embeddings model initialized successfully")
        except Exception as e:
            logger.error(f"Failed to initialize embeddings: {e}")
            raise

    def load_document(self, file_path: Union[str, Path]) -> List[Document]:
        """Load a document based on its file type"""
        file_path = Path(file_path)

        if not file_path.exists():
            raise FileNotFoundError(f"File not found: {file_path}")

        file_extension = file_path.suffix.lower()

        try:
            if file_extension == '.pdf':
                loader = PyPDFLoader(str(file_path))
            elif file_extension == '.txt':
                loader = TextLoader(str(file_path))
            else:
                raise ValueError(f"Unsupported file type: {file_extension}")

            documents = loader.load()
            logger.info(f"Loaded {len(documents)} pages/sections from {file_path.name}")
            return documents

        except Exception as e:
            logger.error(f"Failed to load document {file_path}: {e}")
            raise

    def split_documents(self, documents: List[Document]) -> List[Document]:
        """Split documents into smaller chunks"""
        try:
            text_splitter = RecursiveCharacterTextSplitter(
                chunk_size=config.CHUNK_SIZE,
                chunk_overlap=config.CHUNK_OVERLAP
            )
            texts = text_splitter.split_documents(documents)
            logger.info(f"Split documents into {len(texts)} chunks")
            return texts
        except Exception as e:
            logger.error(f"Failed to split documents: {e}")
            raise

    def store_in_pinecone(self, texts: List[Document], namespace: Optional[str] = None) -> PineconeVectorStore:
        """Store document chunks in Pinecone vector database"""
        try:
            self.vector_store = PineconeVectorStore.from_documents(
                documents=texts,
                embedding=self.embeddings,
                index_name=config.PINECONE_INDEX_NAME,
                namespace=namespace
            )
            logger.info(f"Stored {len(texts)} chunks in Pinecone")
            return self.vector_store
        except Exception as e:
            logger.error(f"Failed to store documents in Pinecone: {e}")
            raise

    def ingest_document(self, file_path: Union[str, Path], namespace: Optional[str] = None,
                       progress_callback=None) -> PineconeVectorStore:
        """Complete document ingestion pipeline"""
        try:
            # Step 1: Load document
            if progress_callback:
                progress_callback("Loading document...", 0.2)
            documents = self.load_document(file_path)

            # Step 2: Split into chunks
            if progress_callback:
                progress_callback("Splitting document into chunks...", 0.4)
            texts = self.split_documents(documents)

            # Step 3: Generate embeddings and store
            if progress_callback:
                progress_callback("Generating embeddings and storing in Pinecone...", 0.8)
            vector_store = self.store_in_pinecone(texts, namespace)

            if progress_callback:
                progress_callback("Document ingestion complete!", 1.0)

            logger.info("Document ingestion pipeline completed successfully")
            return vector_store

        except Exception as e:
            logger.error(f"Document ingestion failed: {e}")
            if progress_callback:
                progress_callback(f"Error: {str(e)}", 0.0)
            raise


def main():
    """Main function for command-line usage"""
    # Validate configuration
    if not config.validate_config():
        missing_keys = config.get_missing_keys()
        logger.error(f"Missing required configuration: {missing_keys}")
        print(f"Please set the following environment variables: {missing_keys}")
        return

    # Default file path
    default_file = Path(config.DATA_DIR) / "codebasics_bootcamp_brochure.pdf"

    # Get file path from command line or use default
    if len(sys.argv) > 1:
        file_path = Path(sys.argv[1])
    else:
        file_path = default_file

    if not file_path.exists():
        logger.error(f"File not found: {file_path}")
        print(f"Please place your PDF file at: {file_path}")
        print("Or provide a file path as an argument: python ingest.py /path/to/your/file.pdf")
        return

    # Initialize ingester and process document
    ingester = DocumentIngester()

    try:
        print(f"Starting document ingestion for: {file_path}")
        vector_store = ingester.ingest_document(file_path)
        print("✅ Document ingestion complete! The data is now ready for your chatbot.")

    except Exception as e:
        print(f"❌ Document ingestion failed: {e}")
        logger.error(f"Ingestion failed: {e}")


if __name__ == "__main__":
    main()
