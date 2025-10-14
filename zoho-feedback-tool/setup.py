#!/usr/bin/env python3
"""
Setup script for Zoho Feedback Tool
"""

import os
import sys
import subprocess
from pathlib import Path

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 7):
        print("❌ Python 3.7 or higher is required")
        return False
    print(f"✅ Python {sys.version_info.major}.{sys.version_info.minor} detected")
    return True

def install_requirements():
    """Install required packages"""
    print("📦 Installing requirements...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Requirements installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install requirements: {e}")
        return False

def create_env_file():
    """Create .env file from example if it doesn't exist"""
    env_file = Path(".env")
    example_file = Path(".env.example")
    
    if not env_file.exists() and example_file.exists():
        print("📝 Creating .env file from example...")
        env_file.write_text(example_file.read_text())
        print("✅ .env file created")
        print("⚠️  Please edit .env file with your actual configuration")
        return True
    elif env_file.exists():
        print("✅ .env file already exists")
        return True
    else:
        print("❌ .env.example file not found")
        return False

def make_executable():
    """Make Python files executable"""
    files_to_make_executable = ["main.py", "run_tool.py", "setup.py"]
    
    for file in files_to_make_executable:
        if os.path.exists(file):
            os.chmod(file, 0o755)
            print(f"✅ Made {file} executable")

def create_directories():
    """Create necessary directories"""
    directories = ["logs", "results", "temp"]
    
    for directory in directories:
        Path(directory).mkdir(exist_ok=True)
        print(f"✅ Created directory: {directory}")

def main():
    """Main setup function"""
    print("🚀 Setting up Zoho Feedback Tool...")
    print("=" * 50)
    
    # Check Python version
    if not check_python_version():
        return 1
    
    # Install requirements
    if not install_requirements():
        return 1
    
    # Create .env file
    if not create_env_file():
        return 1
    
    # Make files executable
    make_executable()
    
    # Create directories
    create_directories()
    
    print("\n" + "=" * 50)
    print("✅ Setup completed successfully!")
    print("\nNext steps:")
    print("1. Edit .env file with your configuration")
    print("2. Test configuration: python run_tool.py --config-check")
    print("3. Run processing: python run_tool.py")
    print("\nFor help: python run_tool.py --help")
    
    return 0

if __name__ == "__main__":
    sys.exit(main())