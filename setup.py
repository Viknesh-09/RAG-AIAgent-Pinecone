"""
Setup script for RAG AI Agent
This script helps users set up the environment and dependencies
"""

import os
import sys
import subprocess
from pathlib import Path

def print_banner():
    """Print setup banner"""
    print("=" * 60)
    print("🤖 RAG AI Agent - Setup Script")
    print("=" * 60)
    print()

def check_python_version():
    """Check if Python version is compatible"""
    print("Checking Python version...")
    
    version = sys.version_info
    if version.major == 3 and version.minor >= 8:
        print(f"✅ Python {version.major}.{version.minor}.{version.micro} is compatible")
        return True
    else:
        print(f"❌ Python {version.major}.{version.minor}.{version.micro} is not compatible")
        print("Please install Python 3.8 or higher")
        return False

def install_dependencies():
    """Install required dependencies"""
    print("\nInstalling dependencies...")
    
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Dependencies installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install dependencies: {e}")
        return False

def setup_environment():
    """Set up environment file"""
    print("\nSetting up environment...")
    
    env_file = Path(".env")
    env_example = Path(".env.example")
    
    if env_file.exists():
        print("⚠️ .env file already exists")
        response = input("Do you want to overwrite it? (y/N): ")
        if response.lower() != 'y':
            print("Skipping environment setup")
            return True
    
    if env_example.exists():
        # Copy example to .env
        content = env_example.read_text()
        env_file.write_text(content)
        print("✅ Created .env file from template")
        print("📝 Please edit .env file with your API keys")
        return True
    else:
        print("❌ .env.example file not found")
        return False

def create_data_directory():
    """Create data directory if it doesn't exist"""
    print("\nSetting up data directory...")
    
    data_dir = Path("data")
    data_dir.mkdir(exist_ok=True)
    print("✅ Data directory ready")
    return True

def print_next_steps():
    """Print next steps for the user"""
    print("\n" + "=" * 60)
    print("🎉 Setup Complete!")
    print("=" * 60)
    print()
    print("📋 Next Steps:")
    print("1. Edit the .env file with your API keys:")
    print("   - GOOGLE_API_KEY: Get from Google AI Studio")
    print("   - PINECONE_API_KEY: Get from Pinecone console")
    print("   - PINECONE_ENVIRONMENT: Your Pinecone environment")
    print("   - PINECONE_INDEX_NAME: Your Pinecone index name")
    print()
    print("2. Create a Pinecone index with 768 dimensions")
    print()
    print("3. Place your documents in the data/ folder")
    print()
    print("4. Run the application:")
    print("   streamlit run src/app.py")
    print()
    print("5. Open your browser and start chatting!")
    print()
    print("📚 For more information, see README.md")
    print()

def main():
    """Main setup function"""
    print_banner()
    
    # Check Python version
    if not check_python_version():
        return False
    
    # Install dependencies
    if not install_dependencies():
        return False
    
    # Setup environment
    if not setup_environment():
        return False
    
    # Create data directory
    if not create_data_directory():
        return False
    
    # Print next steps
    print_next_steps()
    
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
