import streamlit as st
import os
from utils.extractor import extract_text_from_pdf, extract_text_from_image
from utils.analyzer import analyze_post

# Set page config
st.set_page_config(
    page_title="Social Media Content Analyzer",
    page_icon="📱",
    layout="wide",
    initial_sidebar_state="expanded"
)

# App Title & Description
st.title("📱 Social Media Content Analyzer")
st.markdown("""
Upload your social media post draft (as a PDF or an Image/Scanned Document) to extract the text, 
receive an engagement analysis, and get optimization suggestions powered by AI.
""")

# Sidebar for configuration
st.sidebar.header("Configuration")

# Resolve default API Key from environment or Streamlit secrets
default_key = None
try:
    if "GEMINI_API_KEY" in st.secrets:
        default_key = st.secrets["GEMINI_API_KEY"]
except Exception:
    pass

if not default_key:
    default_key = os.environ.get("GEMINI_API_KEY")

if default_key:
    st.sidebar.success("🔑 API Key configured via system settings.")
    api_key_input = st.sidebar.text_input(
        "Override Gemini API Key (Optional)",
        type="password",
        help="Leave blank to use the pre-configured key, or enter a new one to override it."
    )
else:
    api_key_input = st.sidebar.text_input(
        "Enter your Gemini API Key",
        type="password",
        help="Get a free key from Google AI Studio. You can also configure this as an environment variable or secret (GEMINI_API_KEY)."
    )

# Resolve final API Key
gemini_key = api_key_input or default_key

st.sidebar.markdown("---")
st.sidebar.markdown("""
### How to Use:
1. Upload your draft (PDF, PNG, JPG, JPEG).
2. The app will extract the text.
3. The AI will analyze the content and suggest engagement improvements.
""")

# File Uploader
uploaded_file = st.file_uploader(
    "Choose a PDF or Image file", 
    type=["pdf", "png", "jpg", "jpeg"]
)

if uploaded_file is not None:
    file_type = uploaded_file.name.split('.')[-1].lower()
    
    st.info(f"File uploaded successfully: **{uploaded_file.name}**")
    
    # 1. Text Extraction Step
    extracted_text = ""
    with st.spinner("Extracting text from file..."):
        try:
            if file_type == 'pdf':
                extracted_text = extract_text_from_pdf(uploaded_file)
            else:
                # Resolve API key for image OCR fallback if needed
                extracted_text = extract_text_from_image(uploaded_file, api_key=gemini_key)
        except Exception as e:
            st.error(f"Error during text extraction: {e}")
            st.stop()
            
    if not extracted_text:
        st.warning("No readable text could be extracted from the file. Please try another file with visible text.")
        st.stop()
        
    # Show extracted text to user
    with st.expander("📄 View Extracted Text", expanded=True):
        st.text_area("Extracted Draft:", value=extracted_text, height=200, disabled=True)
        
    # Check if API Key is configured before running AI analysis
    if not gemini_key:
        st.warning("⚠️ Please provide a **Gemini API Key** in the sidebar to run the engagement analysis.")
        st.stop()
        
    # 2. AI Analysis Step
    with st.spinner("Analyzing content and generating improvements..."):
        try:
            analysis = analyze_post(extracted_text, api_key=gemini_key)
        except Exception as e:
            st.error(f"Analysis failed: {e}")
            st.stop()
            
    st.success("Analysis Complete!")
    
    # Render Analysis Results
    col1, col2 = st.columns([1, 2])
    
    with col1:
        # Engagement Score Card
        score = analysis.get("score", 0)
        st.metric(label="Engagement Score", value=f"{score}/10")
        
        # Color coding for engagement score description
        if score >= 8:
            st.success("High potential engagement!")
        elif score >= 5:
            st.info("Moderate potential engagement.")
        else:
            st.warning("Needs improvement to drive engagement.")
            
        # Sentiment Card
        sentiment = analysis.get("sentiment", "Neutral")
        sentiment_colors = {
            "Positive": "🟢 Positive",
            "Neutral": "🟡 Neutral",
            "Negative": "🔴 Negative"
        }
        st.markdown(f"**Post Sentiment**: {sentiment_colors.get(sentiment, sentiment)}")
        
    with col2:
        # Strengths Section
        st.subheader("💪 Key Strengths")
        strengths = analysis.get("strengths", [])
        if strengths:
            for strength in strengths:
                st.markdown(f"- {strength}")
        else:
            st.write("No strengths highlighted.")
            
    st.markdown("---")
    
    col3, col4 = st.columns(2)
    
    with col3:
        # Recommendations Section
        st.subheader("🚀 Actionable Improvement Suggestions")
        recommendations = analysis.get("recommendations", [])
        if recommendations:
            for rec in recommendations:
                st.markdown(f"- {rec}")
        else:
            st.write("No recommendations provided.")
            
    with col4:
        # Optimized Draft Section
        st.subheader("✨ Optimized Post Draft")
        optimized_post = analysis.get("optimized_post", "")
        if optimized_post:
            st.text_area("Copy your optimized post:", value=optimized_post, height=250)
        else:
            st.write("Could not generate an optimized draft.")
            
    st.balloons()
