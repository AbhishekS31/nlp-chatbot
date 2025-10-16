# 🧠 Mental Health Companion Chatbot

## 📋 Project Overview
An advanced mental health companion chatbot with real-time NLP analysis. Provides emotional support, crisis intervention, coping strategies, and visualizes text processing through interactive experiments. Built with Streamlit and powered by comprehensive natural language processing techniques.

## 🎯 Key Features
- ✅ **Real-time emotion & entity recognition** from user messages
- ✅ **Crisis detection & intervention** with immediate resource links
- ✅ **10 Live NLP experiments** showing tokenization, POS tagging, N-grams, etc.
- ✅ **Interactive word cloud generation** for message analysis
- ✅ **Mental health entity detection** (symptoms, emotions, coping mechanisms)
- ✅ **Text similarity analysis** for comparing emotional states
- ✅ **Beautiful gradient UI** with chat interface and analysis panels
- ✅ **Conversation statistics** tracking emotions and interventions

## 🧪 NLP Experiments Included
1. **Smart Tokenization** - Text cleaning and validation
2. **Text Preprocessing** - Stop word removal and stemming
3. **Morphological Analysis** - Word structure breakdown
4. **N-Gram Patterns** - Phrase frequency analysis
5. **POS Tagging** - Part-of-speech identification
6. **Text Chunking** - Semantic grouping
7. **Named Entity Recognition** - Mental health term extraction
8. **Text Similarity** - Emotional comparison tool
9. **Word Cloud Visualization** - Visual text representation

## 💻 Installation & Setup

### Prerequisites
- Python 3.11+
- Virtual environment (recommended)

### Step 1: Clone and Setup
```bash
# Navigate to project directory
cd /Users/abhishek/project/nlpchatbot/healthcare-chatbot

# Activate virtual environment
source myenv/bin/activate  # On Mac/Linux
# or
myenv\Scripts\activate     # On Windows

# Install dependencies
pip install -r requirements.txt
```

### Step 2: Install Optional Libraries (for enhanced features)
```bash
# For word clouds and advanced visualizations
pip install wordcloud matplotlib plotly pandas

# For better performance (optional)
pip install watchdog
```

### Step 3: Run the Application
```bash
streamlit run enhanced_healthcare_chatbot.py
```

## 🌐 Access URLs
- **Local**: http://localhost:8501
- **Network**: http://192.168.186.169:8501

## 📱 Example Interactions
- **Anxiety**: "I've been feeling really anxious lately"
- **Depression**: "I feel sad and can't get motivated"
- **Crisis**: "I'm having dark thoughts"
- **Coping**: "How can I manage my stress?"
- **Sleep**: "I can't sleep and it's affecting my work"

## 🔧 Technical Architecture
- **Frontend**: Streamlit with custom CSS styling
- **NLP Engine**: Custom implementation with regex patterns
- **Visualization**: Plotly charts, matplotlib word clouds
- **Data Processing**: Pandas for analysis, Counter for frequency
- **Crisis Detection**: Pattern matching with immediate intervention
- **Entity Recognition**: Mental health domain-specific terms

## 📊 Live Analysis Features
- **Token Length Visualization** - Bar charts of word analysis
- **POS Distribution** - Part-of-speech frequency charts
- **N-gram Patterns** - Pie charts of phrase combinations
- **Entity Color Coding** - Visual categorization of mental health terms
- **Similarity Gauge** - Real-time emotional comparison
- **Word Frequency Trees** - Interactive word analysis

## 🆘 Crisis Resources Included
- **National Suicide Prevention Lifeline**: 988
- **Crisis Text Line**: Text HOME to 741741
- **International resources** for global users

## 📚 Mental Health Domains Covered
- **Symptoms**: Anxiety, depression, stress, panic, insomnia
- **Emotions**: Happy, sad, angry, overwhelmed, guilty
- **Coping Mechanisms**: Meditation, therapy, exercise, mindfulness
- **Professionals**: Therapist, psychiatrist, counselor
- **Conditions**: PTSD, bipolar, OCD, ADHD, eating disorders

## 🎨 UI Features
- **Gradient backgrounds** for calming user experience
- **Two-panel layout**: Chat on left, NLP analysis on right
- **Real-time updates** of conversation statistics
- **Expandable experiment cards** for detailed analysis
- **Crisis resource panel** for immediate help access

## 🔒 Privacy & Safety
- **No data storage** - conversations are session-only
- **Crisis intervention** - Immediate detection and resource provision
- **PHI/PII protection** - No personal health information stored
- **Local processing** - All analysis happens on device

## 🚀 Performance Tips
- Install `watchdog` for better file monitoring
- Use `pip install --upgrade pip` for latest package manager
- Enable hardware acceleration for matplotlib rendering

**💙 Your mental health matters. Start a supportive conversation today.**
