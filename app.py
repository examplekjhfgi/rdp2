import streamlit as st
import google.generativeai as genai
import tempfile
import os

# --- 1. API Configuration ---
GOOGLE_API_KEY = "YOUR_GEMINI_API_KEY" # Ekhane apnar key-ti boshan
genai.configure(api_key=GOOGLE_API_KEY)

# --- 2. Professional UI Styling ---
st.set_page_config(page_title="AI Video SEO Pro", layout="wide")
st.markdown("""
    <style>
    .main { background-color: #0b0e14; color: #e0e0e0; }
    .stButton>button { 
        background: linear-gradient(45deg, #00f2fe 0%, #4facfe 100%); 
        color: white; border: none; padding: 10px 24px; border-radius: 8px; font-weight: bold;
    }
    .result-card {
        background: rgba(255, 255, 255, 0.05);
        backdrop-filter: blur(10px);
        border-radius: 15px;
        padding: 20px;
        border: 1px solid rgba(255, 255, 255, 0.1);
        margin-bottom: 20px;
    }
    </style>
    """, unsafe_allow_html=True)

# --- 3. App Header ---
st.title("🚀 AI Video SEO Generator")
st.write("Upload your video and get high-ranking SEO details for your social media.")

# --- 4. Sidebar & Input ---
with st.sidebar:
    st.header("Settings")
    platform = st.radio("Target Platform", ["YouTube", "Facebook", "TikTok"])
    st.info("Using Gemini 1.5 Flash for Multimodal Analysis")

uploaded_file = st.file_uploader("Upload your video file (MP4, MOV)", type=['mp4', 'mov'])

# --- 5. Logic & Processing ---
if st.button("Generate Full SEO Details"):
    if uploaded_file is not None:
        with st.spinner(f'AI is analyzing your video for {platform}...'):
            # Save temporary file
            tfile = tempfile.NamedTemporaryFile(delete=False)
            tfile.write(uploaded_file.read())
            
            # Upload to Gemini
            video_file = genai.upload_file(path=tfile.name)
            
            # Model Setup
            model = genai.GenerativeModel(model_name="gemini-1.5-flash")
            
            # Platform Specific Prompting
            prompt = f"""
            Task: Perform FULL SEO analysis for this video on {platform}.
            Steps:
            1. Extract the full transcript.
            2. Analyze the main topics and keywords.
            3. Provide:
               - For YouTube: 3 Catchy Titles, 1 Long Description (SEO-rich), 15 Tags, and Meta Data.
               - For Facebook/TikTok: A viral caption, short SEO description, and 10-15 trending hashtags.
            Format: Use Markdown with clear headings and bullet points.
            """
            
            response = model.generate_content([video_file, prompt])
            
            # Display Result
            st.markdown(f"### ✨ Your SEO Strategy for {platform}")
            st.markdown(f'<div class="result-card">{response.text}</div>', unsafe_allow_html=True)
            
            # Cleanup
            os.unlink(tfile.name)
    else:
        st.error("Please upload a video first!")
