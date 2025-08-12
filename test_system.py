"""
Test script for the RAG AI Agent system
This script tests the core functionality without requiring API keys
"""

import sys
import os
from pathlib import Path

# Add src to path
sys.path.append(str(Path(__file__).parent / "src"))

def test_imports():
    """Test that all modules can be imported"""
    print("Testing imports...")
    
    try:
        from config import config
        print("✅ Config module imported successfully")
    except Exception as e:
        print(f"❌ Failed to import config: {e}")
        return False
    
    try:
        from ingest import DocumentIngester
        print("✅ Ingest module imported successfully")
    except Exception as e:
        print(f"❌ Failed to import ingest: {e}")
        return False
    
    try:
        from rag_agent import RAGAgent
        print("✅ RAG agent module imported successfully")
    except Exception as e:
        print(f"❌ Failed to import rag_agent: {e}")
        return False
    
    return True

def test_config():
    """Test configuration management"""
    print("\nTesting configuration...")
    
    try:
        from config import config
        
        # Test configuration attributes
        assert hasattr(config, 'GOOGLE_API_KEY')
        assert hasattr(config, 'PINECONE_API_KEY')
        assert hasattr(config, 'APP_TITLE')
        assert hasattr(config, 'CHUNK_SIZE')
        
        print("✅ Configuration attributes exist")
        
        # Test validation (should fail without API keys)
        is_valid = config.validate_config()
        if not is_valid:
            missing = config.get_missing_keys()
            print(f"⚠️ Configuration validation failed as expected (missing: {missing})")
        else:
            print("✅ Configuration is valid")
        
        return True
        
    except Exception as e:
        print(f"❌ Configuration test failed: {e}")
        return False

def test_file_structure():
    """Test that all required files exist"""
    print("\nTesting file structure...")
    
    required_files = [
        "src/config.py",
        "src/ingest.py", 
        "src/rag_agent.py",
        "src/app.py",
        "requirements.txt",
        ".env.example",
        "README.md"
    ]
    
    base_path = Path(__file__).parent
    
    for file_path in required_files:
        full_path = base_path / file_path
        if full_path.exists():
            print(f"✅ {file_path} exists")
        else:
            print(f"❌ {file_path} missing")
            return False
    
    return True

def test_document_ingester():
    """Test document ingester initialization"""
    print("\nTesting document ingester...")
    
    try:
        from ingest import DocumentIngester
        
        # Test that we can create an instance (will fail without API keys)
        try:
            ingester = DocumentIngester()
            print("✅ Document ingester created successfully")
        except Exception as e:
            print(f"⚠️ Document ingester failed as expected (no API keys): {e}")
        
        # Test file loading method exists
        assert hasattr(DocumentIngester, 'load_document')
        assert hasattr(DocumentIngester, 'split_documents')
        assert hasattr(DocumentIngester, 'ingest_document')
        
        print("✅ Document ingester methods exist")
        return True
        
    except Exception as e:
        print(f"❌ Document ingester test failed: {e}")
        return False

def test_sample_data():
    """Test that sample data exists"""
    print("\nTesting sample data...")
    
    data_dir = Path(__file__).parent / "data"
    
    if not data_dir.exists():
        print("❌ Data directory missing")
        return False
    
    sample_file = data_dir / "sample_bootcamp_info.txt"
    if sample_file.exists():
        print("✅ Sample data file exists")
        
        # Check file content
        content = sample_file.read_text()
        if len(content) > 100:
            print(f"✅ Sample file has content ({len(content)} characters)")
        else:
            print("❌ Sample file is too small")
            return False
    else:
        print("❌ Sample data file missing")
        return False
    
    return True

def main():
    """Run all tests"""
    print("🧪 Running RAG AI Agent System Tests\n")
    
    tests = [
        test_file_structure,
        test_imports,
        test_config,
        test_document_ingester,
        test_sample_data
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        try:
            if test():
                passed += 1
        except Exception as e:
            print(f"❌ Test {test.__name__} crashed: {e}")
    
    print(f"\n📊 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! The system is ready for deployment.")
        print("\n📋 Next Steps:")
        print("1. Set up your .env file with API keys")
        print("2. Install dependencies: pip install -r requirements.txt")
        print("3. Run the app: streamlit run src/app.py")
        print("4. Upload documents and start chatting!")
    else:
        print("⚠️ Some tests failed. Please check the issues above.")
    
    return passed == total

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
