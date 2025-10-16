import re
import string
import math
from collections import defaultdict, Counter
import streamlit as st
from datetime import datetime

# Optional imports for advanced visualizations
try:
    import plotly.graph_objects as go
    import plotly.express as px
    import pandas as pd
    PLOTLY_AVAILABLE = True
except ImportError:
    PLOTLY_AVAILABLE = False
    # Create dummy classes to prevent errors
    class DummyPandas:
        def DataFrame(self, *args, **kwargs):
            return None
    pd = DummyPandas()

# Optional word cloud imports
try:
    from wordcloud import WordCloud
    import matplotlib.pyplot as plt
    import io
    WORDCLOUD_AVAILABLE = True
except ImportError:
    WORDCLOUD_AVAILABLE = False

class MentalHealthChatbotNLP:
    def __init__(self):
        # Initialize all NLP components
        self.stopwords = self._load_stopwords()
        self.medical_entities = self._load_medical_entities()
        self.pos_patterns = self._load_pos_patterns()
        self.medical_rules = self._load_medical_rules()
        
    def _load_stopwords(self):
        return {
            'a', 'an', 'and', 'are', 'as', 'at', 'be', 'by', 'for', 'from',
            'has', 'he', 'in', 'is', 'it', 'its', 'of', 'on', 'that', 'the',
            'to', 'was', 'will', 'with', 'i', 'me', 'my', 'mine', 'you', 'your',
            'am', 'can', 'could', 'should', 'would', 'do', 'does', 'did'
        }
    
    def _load_medical_entities(self):
        return {
            # Mental Health Symptoms
            'anxiety': 'MENTAL_SYMPTOM', 'depression': 'MENTAL_SYMPTOM', 'stress': 'MENTAL_SYMPTOM',
            'panic': 'MENTAL_SYMPTOM', 'fear': 'MENTAL_SYMPTOM', 'worry': 'MENTAL_SYMPTOM',
            'sadness': 'MENTAL_SYMPTOM', 'loneliness': 'MENTAL_SYMPTOM', 'anger': 'MENTAL_SYMPTOM',
            'irritability': 'MENTAL_SYMPTOM', 'mood swings': 'MENTAL_SYMPTOM', 'fatigue': 'MENTAL_SYMPTOM',
            'insomnia': 'MENTAL_SYMPTOM', 'nightmares': 'MENTAL_SYMPTOM', 'restlessness': 'MENTAL_SYMPTOM',
            
            # Mental Health Conditions
            'ptsd': 'MENTAL_CONDITION', 'bipolar': 'MENTAL_CONDITION', 'schizophrenia': 'MENTAL_CONDITION',
            'ocd': 'MENTAL_CONDITION', 'adhd': 'MENTAL_CONDITION', 'autism': 'MENTAL_CONDITION',
            'eating disorder': 'MENTAL_CONDITION', 'addiction': 'MENTAL_CONDITION',
            
            # Emotions
            'happy': 'EMOTION', 'sad': 'EMOTION', 'angry': 'EMOTION', 'excited': 'EMOTION',
            'calm': 'EMOTION', 'nervous': 'EMOTION', 'confident': 'EMOTION', 'hopeless': 'EMOTION',
            'overwhelmed': 'EMOTION', 'guilty': 'EMOTION', 'ashamed': 'EMOTION',
            
            # Coping Mechanisms
            'meditation': 'COPING', 'therapy': 'COPING', 'exercise': 'COPING',
            'breathing': 'COPING', 'mindfulness': 'COPING', 'journaling': 'COPING',
            'support group': 'COPING', 'counseling': 'COPING',
            
            # Mental Health Professionals
            'therapist': 'PROFESSIONAL', 'psychiatrist': 'PROFESSIONAL', 'psychologist': 'PROFESSIONAL',
            'counselor': 'PROFESSIONAL', 'social worker': 'PROFESSIONAL'
        }
    
    def _load_pos_patterns(self):
        return {
            'NOUN': r'\b(?:anxiety|depression|therapy|counselor|therapist|meditation|stress|mind|thoughts|feelings)\b',
            'VERB': r'\b(?:feel|think|worry|struggle|cope|manage|help|support|understand|express)\b',
            'ADJECTIVE': r'\b(?:anxious|depressed|overwhelmed|stressed|calm|peaceful|hopeful|sad|angry|tired)\b',
            'PRONOUN': r'\b(?:i|you|he|she|it|they|we|my|your|his|her)\b'
        }
    
    def _load_medical_rules(self):
        return {
            'crisis': {
                'patterns': [r'suicide', r'kill myself', r'end my life', r'want to die', r'self harm', r'cut myself'],
                'response': "🚨 CRISIS: Please reach out for immediate help. Call 988 (Suicide & Crisis Lifeline) or text 'HELLO' to 741741. You're not alone, and help is available."
            },
            'symptoms': {
                'anxiety': "🌸 For anxiety, try deep breathing exercises, grounding techniques (5-4-3-2-1 method), or mindfulness meditation. Consider talking to a therapist if symptoms persist.",
                'depression': "💙 For depression, gentle exercise, maintaining routines, and connecting with loved ones can help. Professional support from a therapist or counselor is highly recommended.",
                'stress': "🌱 For stress management, try relaxation techniques, time management, exercise, or talking to someone you trust. Regular self-care is important.",
                'panic': "🕊️ During panic attacks, focus on slow, deep breathing. Ground yourself by naming 5 things you see, 4 you hear, 3 you touch, 2 you smell, 1 you taste.",
                'insomnia': "🌙 For better sleep, maintain a regular sleep schedule, create a calming bedtime routine, avoid screens before bed, and consider relaxation techniques."
            },
            'coping_strategies': {
                'patterns': [r'coping', r'manage', r'handle', r'deal with'],
                'response': "🌟 Healthy coping strategies include: mindfulness meditation, regular exercise, journaling, connecting with friends, creative activities, and seeking professional support when needed."
            },
            'self_care': {
                'patterns': [r'self care', r'take care', r'wellness', r'mental health'],
                'response': "🌺 Self-care ideas: Take breaks, practice gratitude, spend time in nature, engage in hobbies, maintain social connections, get adequate sleep, and be kind to yourself."
            }
        }

    # Experiment 2: Tokenization and Filtration
    def tokenize_and_filter(self, text):
        # Remove punctuation and convert to lowercase
        text = text.lower()
        text = re.sub(r'[^\w\s]', ' ', text)
        
        # Tokenization
        tokens = text.split()
        
        # Script validation (check for non-English characters)
        valid_tokens = []
        for token in tokens:
            if re.match(r'^[a-zA-Z]+$', token):
                valid_tokens.append(token)
        
        return valid_tokens, tokens

    # Experiment 3: Stop Word Removal and Stemming
    def remove_stopwords_and_stem(self, tokens):
        # Stop word removal
        filtered_tokens = [token for token in tokens if token not in self.stopwords]
        
        # Simple stemming (suffix removal)
        stemmed_tokens = []
        for token in filtered_tokens:
            stemmed = self._simple_stem(token)
            stemmed_tokens.append(stemmed)
        
        return filtered_tokens, stemmed_tokens
    
    def _simple_stem(self, word):
        # Simple suffix removal rules
        suffixes = ['ing', 'ed', 'er', 'est', 'ly', 'tion', 'ness', 's']
        for suffix in suffixes:
            if word.endswith(suffix) and len(word) > len(suffix) + 2:
                return word[:-len(suffix)]
        return word

    # Experiment 4: Morphological Analysis
    def morphological_analysis(self, tokens):
        analysis = []
        for token in tokens:
            morphemes = self._analyze_morphemes(token)
            analysis.append({
                'word': token,
                'morphemes': morphemes,
                'type': self._word_type(token)
            })
        return analysis
    
    def _analyze_morphemes(self, word):
        # Simple morpheme analysis
        prefixes = ['un', 'pre', 'dis', 'mis', 're']
        suffixes = ['ing', 'ed', 'er', 'est', 'ly', 'tion', 'ness']
        
        morphemes = []
        remaining = word
        
        # Check for prefixes
        for prefix in prefixes:
            if remaining.startswith(prefix):
                morphemes.append(prefix + '-')
                remaining = remaining[len(prefix):]
                break
        
        # Check for suffixes
        for suffix in suffixes:
            if remaining.endswith(suffix):
                root = remaining[:-len(suffix)]
                if len(root) > 2:
                    morphemes.extend([root, '-' + suffix])
                    return morphemes
        
        morphemes.append(remaining)
        return morphemes
    
    def _word_type(self, word):
        if word in ['anxiety', 'depression', 'stress', 'therapy']:
            return 'mental_health_term'
        elif word in ['i', 'you', 'my', 'your']:
            return 'pronoun'
        else:
            return 'general'

    # Experiment 5: N-Gram Model
    def generate_ngrams(self, tokens, n=2):
        ngrams = []
        for i in range(len(tokens) - n + 1):
            ngram = tuple(tokens[i:i+n])
            ngrams.append(ngram)
        
        # Calculate frequencies
        ngram_freq = Counter(ngrams)
        return ngrams, ngram_freq

    # Experiment 6: POS Tagging
    def pos_tagging(self, tokens):
        tagged_tokens = []
        for token in tokens:
            pos_tag = self._get_pos_tag(token)
            tagged_tokens.append((token, pos_tag))
        return tagged_tokens
    
    def _get_pos_tag(self, token):
        for pos, pattern in self.pos_patterns.items():
            if re.match(pattern, token, re.IGNORECASE):
                return pos
        return 'OTHER'

    # Experiment 7: Chunking
    def chunk_text(self, tagged_tokens):
        chunks = []
        current_chunk = []
        chunk_type = None
        
        for token, pos in tagged_tokens:
            if pos in ['NOUN', 'ADJECTIVE'] and token in self.medical_entities:
                if chunk_type != 'MENTAL_HEALTH':
                    if current_chunk:
                        chunks.append((chunk_type, current_chunk))
                    current_chunk = [token]
                    chunk_type = 'MENTAL_HEALTH'
                else:
                    current_chunk.append(token)
            else:
                if current_chunk:
                    chunks.append((chunk_type, current_chunk))
                    current_chunk = []
                    chunk_type = None
        
        if current_chunk:
            chunks.append((chunk_type, current_chunk))
        
        return chunks

    # Experiment 8: Named Entity Recognition
    def recognize_entities(self, text):
        entities = defaultdict(list)
        text_lower = text.lower()
        
        for entity, category in self.medical_entities.items():
            if entity in text_lower:
                entities[category].append(entity)
        
        return dict(entities)

    # Experiment 9: Text Similarity
    def calculate_similarity(self, text1, text2):
        # Simple Jaccard similarity
        tokens1 = set(self.tokenize_and_filter(text1)[0])
        tokens2 = set(self.tokenize_and_filter(text2)[0])
        
        intersection = tokens1.intersection(tokens2)
        union = tokens1.union(tokens2)
        
        if len(union) == 0:
            return 0.0
        
        jaccard_similarity = len(intersection) / len(union)
        return jaccard_similarity

    # Word Cloud Data (Experiment 10)
    def generate_word_frequency(self, text):
        tokens = self.tokenize_and_filter(text)[0]
        filtered_tokens = self.remove_stopwords_and_stem(tokens)[0]
        return Counter(filtered_tokens)
    
    def generate_word_cloud(self, text):
        """Generate a word cloud image from text"""
        try:
            # Get word frequencies
            word_freq = self.generate_word_frequency(text)
            
            if not word_freq:
                return None, "No words available for word cloud"
            
            if not WORDCLOUD_AVAILABLE:
                return None, "WordCloud library not available. Install with: pip install wordcloud matplotlib"
            
            # Create word cloud with mental health themed colors
            wordcloud = WordCloud(
                width=800, 
                height=400,
                background_color='white',
                colormap='plasma',  # Beautiful mental health color scheme
                max_words=30,
                relative_scaling=0.6,
                random_state=42,
                collocations=False,
                prefer_horizontal=0.9,
                min_font_size=10,
                max_font_size=100
            ).generate_from_frequencies(word_freq)
            
            # Create matplotlib figure
            fig, ax = plt.subplots(figsize=(12, 6), facecolor='white')
            ax.imshow(wordcloud, interpolation='bilinear')
            ax.axis('off')
            ax.set_title('🌥️ Word Cloud Analysis', fontsize=18, pad=20, color='#4A4A4A', weight='bold')
            
            # Save to bytes buffer
            buffer = io.BytesIO()
            plt.savefig(buffer, format='png', bbox_inches='tight', dpi=150, facecolor='white', edgecolor='none')
            buffer.seek(0)
            plt.close(fig)  # Close figure to free memory
            
            return buffer, "Word cloud generated successfully"
            
        except Exception as e:
            return None, f"Error generating word cloud: {str(e)}"

    # Main processing pipeline
    def process_user_input(self, user_input):
        # Store all analysis results
        analysis_results = {}
        
        # Step 1: Tokenization and Filtration
        valid_tokens, all_tokens = self.tokenize_and_filter(user_input)
        analysis_results['tokenization'] = {
            'original_text': user_input,
            'all_tokens': all_tokens,
            'valid_tokens': valid_tokens
        }
        
        # Step 2: Stop word removal and stemming
        filtered_tokens, stemmed_tokens = self.remove_stopwords_and_stem(valid_tokens)
        analysis_results['preprocessing'] = {
            'filtered_tokens': filtered_tokens,
            'stemmed_tokens': stemmed_tokens
        }
        
        # Step 3: Morphological analysis
        morphology = self.morphological_analysis(filtered_tokens)
        analysis_results['morphology'] = morphology
        
        # Step 4: N-grams
        ngrams, ngram_freq = self.generate_ngrams(filtered_tokens, 2)
        analysis_results['ngrams'] = {
            'bigrams': ngrams[:5],  # Show first 5
            'frequencies': dict(list(ngram_freq.items())[:5])
        }
        
        # Step 5: POS tagging
        pos_tags = self.pos_tagging(filtered_tokens)
        analysis_results['pos_tagging'] = pos_tags
        
        # Step 6: Chunking
        chunks = self.chunk_text(pos_tags)
        analysis_results['chunking'] = chunks
        
        # Step 7: Named Entity Recognition
        entities = self.recognize_entities(user_input)
        analysis_results['entities'] = entities
        
        # Step 8: Generate response
        response = self._generate_response(user_input, entities)
        analysis_results['response'] = response
        
        # Step 9: Word frequency for word cloud
        word_freq = self.generate_word_frequency(user_input)
        analysis_results['word_frequency'] = dict(word_freq.most_common(10))
        
        return analysis_results
    
    def _generate_response(self, user_input, entities):
        text_lower = user_input.lower()
        
        # Check for crisis situations
        for pattern in self.medical_rules['crisis']['patterns']:
            if re.search(pattern, text_lower):
                return self.medical_rules['crisis']['response']
        
        # Check for symptoms
        for symptom, response in self.medical_rules['symptoms'].items():
            if symptom in text_lower:
                return response
        
        # Check for coping strategies
        for pattern in self.medical_rules['coping_strategies']['patterns']:
            if re.search(pattern, text_lower):
                return self.medical_rules['coping_strategies']['response']
        
        # Check for self-care queries
        for pattern in self.medical_rules['self_care']['patterns']:
            if re.search(pattern, text_lower):
                return self.medical_rules['self_care']['response']
        
        # Greetings
        if any(greeting in text_lower for greeting in ['hi', 'hello', 'hey', 'good morning', 'good evening']):
            return "🌟 Hello! I'm your mental health companion. I'm here to listen and support you. How are you feeling today?"
        
        # Farewells
        if any(farewell in text_lower for farewell in ['bye', 'goodbye', 'see you', 'take care']):
            return "🌈 Take care of yourself! Remember, it's okay to not be okay sometimes. I'm here whenever you need support. Stay strong! 💝"
        
        # Default response with detected entities
        if entities:
            entity_info = ", ".join([f"{cat.replace('_', ' ').title()}: {', '.join(ents)}" for cat, ents in entities.items()])
            return f"🧠 I noticed you mentioned: {entity_info}. I'm here to support you. Would you like to talk more about how you're feeling or explore some coping strategies?"
        
        return "💙 I'm here to listen and support your mental wellbeing. Feel free to share what's on your mind, or ask me about coping strategies, self-care tips, or mental health resources."

# Streamlit App
def main():
    st.set_page_config(page_title="Mental Health Companion", page_icon="🧠", layout="wide")
    
    # Custom CSS for cool chatbot design
    st.markdown("""
    <style>
    .main-header {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 10px;
        margin-bottom: 2rem;
        text-align: center;
    }
    .main-header h1 {
        color: white;
        font-size: 2.5rem;
        margin: 0;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
    }
    .main-header p {
        color: white;
        font-size: 1.2rem;
        margin: 0.5rem 0 0 0;
        opacity: 0.9;
    }
    .chat-container {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
        border-radius: 15px;
        padding: 1.5rem;
        box-shadow: 0 10px 30px rgba(0,0,0,0.1);
        margin-bottom: 1rem;
    }
    .nlp-container {
        background: linear-gradient(135deg, #ffecd2 0%, #fcb69f 100%);
        border-radius: 15px;
        padding: 1.5rem;
        box-shadow: 0 10px 30px rgba(0,0,0,0.1);
    }
    .experiment-card {
        background: white;
        border-radius: 10px;
        padding: 1rem;
        margin: 0.5rem 0;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
        border-left: 4px solid #667eea;
    }
    .metric-card {
        background: linear-gradient(45deg, #667eea, #764ba2);
        color: white;
        padding: 1rem;
        border-radius: 10px;
        text-align: center;
        margin: 0.5rem 0;
    }
    .stChatMessage {
        background: rgba(255,255,255,0.9);
        border-radius: 15px;
        padding: 1rem;
        margin: 0.5rem 0;
        box-shadow: 0 2px 10px rgba(0,0,0,0.1);
    }
    </style>
    """, unsafe_allow_html=True)
    
    # Header
    st.markdown("""
    <div class="main-header">
        <h1>🧠 Mental Health Companion Chatbot</h1>
        <p>Your personal therapist powered by advanced NLP • Safe • Confidential </p>
    </div>
    """, unsafe_allow_html=True)
    
    # Initialize chatbot
    if 'chatbot' not in st.session_state:
        st.session_state.chatbot = MentalHealthChatbotNLP()
    
    if 'messages' not in st.session_state:
        st.session_state.messages = []
    
    if 'conversation_stats' not in st.session_state:
        st.session_state.conversation_stats = {
            'total_messages': 0,
            'emotions_detected': [],
            'coping_strategies_suggested': 0,
            'crisis_interventions': 0
        }
    
    # Chat input (must be outside columns)
    if prompt := st.chat_input("Share what's on your mind... I'm here to listen 💙"):
        # Update stats
        st.session_state.conversation_stats['total_messages'] += 1
        
        # Add user message
        st.session_state.messages.append({"role": "user", "content": prompt})
        
        # Process input and get analysis
        analysis = st.session_state.chatbot.process_user_input(prompt)
        
        # Update conversation stats
        if analysis['entities']:
            for entity_type, entities in analysis['entities'].items():
                if entity_type == 'EMOTION':
                    st.session_state.conversation_stats['emotions_detected'].extend(entities)
                elif entity_type == 'COPING':
                    st.session_state.conversation_stats['coping_strategies_suggested'] += 1
        
        if '🚨 CRISIS' in analysis['response']:
            st.session_state.conversation_stats['crisis_interventions'] += 1
        
        # Add assistant response
        response = analysis['response']
        st.session_state.messages.append({"role": "assistant", "content": response})
        
        # Store analysis for display
        st.session_state.last_analysis = analysis
    
    # Create two columns with different ratios
    col1, col2 = st.columns([3, 2])
    
    with col1:
        st.markdown('<div class="chat-container">', unsafe_allow_html=True)
        st.markdown("### 💬 Your Safe Space to Talk")
        
        # Crisis helpline info
        with st.expander("🆘 Crisis Resources", expanded=False):
            st.markdown("""
            **If you're in crisis, please reach out:**
            - **National Suicide Prevention Lifeline**: 988
            - **Crisis Text Line**: Text HOME to 741741
            - **International Association for Suicide Prevention**: https://www.iasp.info/resources/Crisis_Centres/
            """)
        
        # Display chat messages with enhanced styling
        chat_container = st.container()
        with chat_container:
            for message in st.session_state.messages:
                with st.chat_message(message["role"], avatar="🧠" if message["role"] == "assistant" else "😊"):
                    st.markdown(message["content"])
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="nlp-container">', unsafe_allow_html=True)
        st.markdown("### 🔬 Analysis")
        
        # Library status info
        st.markdown(f"**📚 Libraries Status:** Plotly: {'✅' if PLOTLY_AVAILABLE else '❌'} | WordCloud: {'✅' if WORDCLOUD_AVAILABLE else '❌'}")
        
        # Conversation Statistics
        stats = st.session_state.conversation_stats
        col2a, col2b = st.columns(2)
        
        with col2a:
            st.markdown(f"""
            <div class="metric-card">
                <h3>{stats['total_messages']}</h3>
                <p>Messages</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col2b:
            unique_emotions = len(set(stats['emotions_detected']))
            st.markdown(f"""
            <div class="metric-card">
                <h3>{unique_emotions}</h3>
                <p>Emotions Detected</p>
            </div>
            """, unsafe_allow_html=True)
        
        if 'last_analysis' in st.session_state:
            analysis = st.session_state.last_analysis
            
            # NLP Experiments with enhanced visuals
            st.markdown("#### 🧪 Live NLP Experiments")
            
            with st.expander("🔤 Experiment 2: Smart Tokenization", expanded=True):
                st.markdown('<div class="experiment-card">', unsafe_allow_html=True)
                st.write("**Original Input:**", f"`{analysis['tokenization']['original_text']}`")
                st.write("**Cleaned Tokens:**", analysis['tokenization']['valid_tokens'])
                
                # Token visualization
                if analysis['tokenization']['valid_tokens'] and PLOTLY_AVAILABLE:
                    token_df = pd.DataFrame({
                        'Token': analysis['tokenization']['valid_tokens'],
                        'Length': [len(token) for token in analysis['tokenization']['valid_tokens']]
                    })
                    fig = px.bar(token_df, x='Token', y='Length', title='Token Length Analysis',
                               color='Length', color_continuous_scale='viridis')
                    fig.update_layout(height=300)
                    st.plotly_chart(fig, use_container_width=True)
                elif analysis['tokenization']['valid_tokens']:
                    # Fallback visualization without plotly
                    token_lengths = {token: len(token) for token in analysis['tokenization']['valid_tokens']}
                    st.bar_chart(token_lengths)
                st.markdown('</div>', unsafe_allow_html=True)
            
            with st.expander("🧹 Experiment 3: Text Preprocessing"):
                st.markdown('<div class="experiment-card">', unsafe_allow_html=True)
                col3a, col3b = st.columns(2)
                with col3a:
                    st.write("**After Stop Words:**")
                    st.code(str(analysis['preprocessing']['filtered_tokens']))
                with col3b:
                    st.write("**After Stemming:**")
                    st.code(str(analysis['preprocessing']['stemmed_tokens']))
                st.markdown('</div>', unsafe_allow_html=True)
            
            with st.expander("🔬 Experiment 4: Morphological Analysis"):
                st.markdown('<div class="experiment-card">', unsafe_allow_html=True)
                for item in analysis['morphology'][:3]:
                    st.write(f"**{item['word']}** → {item['morphemes']} `({item['type']})`")
                st.markdown('</div>', unsafe_allow_html=True)
            
            with st.expander("📊 Experiment 5: N-Gram Patterns"):
                st.markdown('<div class="experiment-card">', unsafe_allow_html=True)
                if analysis['ngrams']['frequencies']:
                    if PLOTLY_AVAILABLE:
                        ngram_df = pd.DataFrame(list(analysis['ngrams']['frequencies'].items()), 
                                              columns=['N-gram', 'Frequency'])
                        fig = px.pie(ngram_df, values='Frequency', names='N-gram', 
                                   title='N-gram Distribution')
                        fig.update_layout(height=300)
                        st.plotly_chart(fig, use_container_width=True)
                    else:
                        # Fallback display
                        st.write("**N-gram Frequencies:**")
                        for ngram, freq in analysis['ngrams']['frequencies'].items():
                            st.write(f"- {' '.join(ngram)}: {freq}")
                st.markdown('</div>', unsafe_allow_html=True)
            
            with st.expander("🏷️ Experiment 6: Part-of-Speech Tagging"):
                st.markdown('<div class="experiment-card">', unsafe_allow_html=True)
                pos_data = {}
                for word, pos in analysis['pos_tagging']:
                    pos_data[pos] = pos_data.get(pos, 0) + 1
                
                if pos_data:
                    if PLOTLY_AVAILABLE:
                        pos_df = pd.DataFrame(list(pos_data.items()), columns=['POS', 'Count'])
                        fig = px.bar(pos_df, x='POS', y='Count', title='Part-of-Speech Distribution',
                                   color='Count', color_continuous_scale='plasma')
                        fig.update_layout(height=300)
                        st.plotly_chart(fig, use_container_width=True)
                    else:
                        # Fallback display
                        st.bar_chart(pos_data)
                st.markdown('</div>', unsafe_allow_html=True)
            
            with st.expander("🎯 Experiment 8: Mental Health Entity Detection"):
                st.markdown('<div class="experiment-card">', unsafe_allow_html=True)
                if analysis['entities']:
                    for entity_type, entities in analysis['entities'].items():
                        # Color code different entity types
                        color = {'MENTAL_SYMPTOM': '🔴', 'EMOTION': '💛', 'COPING': '🟢', 
                                'PROFESSIONAL': '🔵', 'MENTAL_CONDITION': '🟠'}.get(entity_type, '⚪')
                        st.write(f"{color} **{entity_type.replace('_', ' ').title()}**: {', '.join(entities)}")
                else:
                    st.write("No mental health entities detected in this message.")
                st.markdown('</div>', unsafe_allow_html=True)
            
            with st.expander("☁️ Experiment 10: Word Cloud Visualization"):
                st.markdown('<div class="experiment-card">', unsafe_allow_html=True)
                if analysis['word_frequency']:
                    # Try to generate word cloud first
                    word_cloud_result, message = st.session_state.chatbot.generate_word_cloud(analysis['tokenization']['original_text'])
                    
                    if word_cloud_result:
                        st.write("**🌥️ Generated Word Cloud:**")
                        st.image(word_cloud_result, use_column_width=True, caption="Word Cloud of your message")
                        st.success(message)
                    else:
                        st.warning(f"Word Cloud Status: {message}")
                        if "not available" in message:
                            st.info("💡 To enable word clouds, run: `pip install wordcloud matplotlib`")
                    
                    # Show frequency data and alternative visualizations
                    col_wc1, col_wc2 = st.columns(2)
                    
                    with col_wc1:
                        st.write("**📊 Word Frequencies:**")
                        for i, (word, freq) in enumerate(list(analysis['word_frequency'].items())[:5], 1):
                            st.write(f"{i}. **{word}**: {freq}")
                    
                    with col_wc2:
                        st.write("**📈 Frequency Chart:**")
                        if PLOTLY_AVAILABLE and len(analysis['word_frequency']) > 1:
                            # Create a more sophisticated word frequency visualization
                            freq_df = pd.DataFrame(list(analysis['word_frequency'].items()), 
                                                 columns=['Word', 'Frequency'])
                            fig = px.bar(freq_df.head(8), x='Word', y='Frequency',
                                       title='Top Words', color='Frequency',
                                       color_continuous_scale='viridis')
                            fig.update_layout(height=250, showlegend=False)
                            st.plotly_chart(fig, use_container_width=True)
                        else:
                            # Fallback display
                            limited_freq = dict(list(analysis['word_frequency'].items())[:8])
                            st.bar_chart(limited_freq)
                else:
                    st.write("⚠️ No words available for visualization.")
                    st.info("Try typing a longer message to see word analysis!")
                st.markdown('</div>', unsafe_allow_html=True)
        
        # Experiment 9: Text Similarity Tool
        st.markdown("#### 📈 Experiment 9: Emotional Similarity")
        st.markdown('<div class="experiment-card">', unsafe_allow_html=True)
        text1 = st.text_input("Compare feeling 1:", "I feel anxious and worried", key="sim1")
        text2 = st.text_input("Compare feeling 2:", "I'm stressed and nervous", key="sim2")
        
        if st.button("🔍 Analyze Similarity"):
            similarity = st.session_state.chatbot.calculate_similarity(text1, text2)
            if PLOTLY_AVAILABLE:
                # Create a gauge chart for similarity
                fig = go.Figure(go.Indicator(
                    mode = "gauge+number+delta",
                    value = similarity * 100,
                    domain = {'x': [0, 1], 'y': [0, 1]},
                    title = {'text': "Similarity %"},
                    gauge = {'axis': {'range': [None, 100]},
                            'bar': {'color': "darkblue"},
                            'steps': [
                                {'range': [0, 50], 'color': "lightgray"},
                                {'range': [50, 80], 'color': "yellow"},
                                {'range': [80, 100], 'color': "green"}],
                            'threshold': {'line': {'color': "red", 'width': 4},
                                        'thickness': 0.75, 'value': 90}}))
                fig.update_layout(height=300)
                st.plotly_chart(fig, use_container_width=True)
            else:
                # Fallback display
                st.metric("Similarity Score", f"{similarity:.2%}")
                st.progress(similarity)
        st.markdown('</div>', unsafe_allow_html=True)
        
        st.markdown('</div>', unsafe_allow_html=True)

if __name__ == "__main__":
    main()