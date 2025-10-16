#!/bin/bash

# Mental Health Companion Chatbot Setup Script
echo "🧠 Setting up Mental Health Companion Chatbot..."

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is required but not installed. Please install Python 3.11+"
    exit 1
fi

# Create virtual environment if it doesn't exist
if [ ! -d "myenv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv myenv
fi

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source myenv/bin/activate

# Upgrade pip
echo "⬆️ Upgrading pip..."
pip install --upgrade pip

# Install dependencies
echo "📚 Installing dependencies..."
pip install -r requirements.txt

# Optional dependencies with error handling
echo "🎨 Installing optional dependencies for enhanced features..."
pip install wordcloud matplotlib plotly pandas || echo "⚠️ Some optional packages failed to install. Basic functionality will still work."

echo "✅ Setup complete!"
echo ""
echo "🚀 To run the chatbot:"
echo "   1. Activate virtual environment: source myenv/bin/activate"
echo "   2. Run the app: streamlit run enhanced_healthcare_chatbot.py"
echo ""
echo "🌐 The app will be available at:"
echo "   Local: http://localhost:8501"
echo ""
echo "💙 Your mental health companion is ready!"