import streamlit as st
import os
import json
from PIL import Image
import uuid

# --- CONFIGURATION ---
DATASET_PATH = "dataset.jsonl"
IMAGE_DIR = "images"

# Ensure directories exist
if not os.path.exists(IMAGE_DIR):
    os.makedirs(IMAGE_DIR)

# --- PREMIUM UI STYLING ---
st.set_page_config(page_title="Vision Archive", page_icon="📸", layout="wide")

st.markdown("""
    <style>
    /* Main Background */
    .stApp {
        background: linear-gradient(135deg, #1a1a2e, #16213e, #0f3460);
        color: white;
    }
    
    /* Glassmorphism Container */
    .main-container {
        background: rgba(255, 255, 255, 0.03);
        backdrop-filter: blur(15px);
        border-radius: 24px;
        padding: 40px;
        border: 1px solid rgba(255, 255, 255, 0.08);
        box-shadow: 0 12px 40px 0 rgba(0, 0, 0, 0.5);
        margin: 20px auto;
        max-width: 900px;
    }
    
    /* Header Styling */
    h1 {
        background: -webkit-linear-gradient(#ffffff, #a8c0ff);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-family: 'Inter', sans-serif;
        font-weight: 700;
        text-align: center;
        font-size: 2.5rem !important;
        margin-bottom: 40px !important;
        letter-spacing: -0.5px;
    }

    /* Input Fields */
    .stTextInput>div>div>input, .stTextArea>div>div>textarea {
        background: rgba(255, 255, 255, 0.05) !important;
        color: white !important;
        border: 1px solid rgba(255, 255, 255, 0.1) !important;
        border-radius: 12px !important;
        transition: all 0.3s ease;
    }

    .stTextInput>div>div>input:focus, .stTextArea>div>div>textarea:focus {
        border-color: #4facfe !important;
        box-shadow: 0 0 0 2px rgba(79, 172, 254, 0.2) !important;
    }
    
    /* Button Styling */
    .stButton>button {
        width: 100%;
        background: #4facfe;
        color: white;
        font-weight: 600;
        padding: 12px;
        border-radius: 12px;
        border: none;
        transition: all 0.2s ease;
        letter-spacing: 0.5px;
    }
    
    .stButton>button:hover {
        background: #3b94e0;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.3);
        transform: translateY(-1px);
    }

    /* Success Message Decorator */
    .stSuccess {
        background-color: rgba(46, 204, 113, 0.1) !important;
        color: #2ecc71 !important;
        border: 1px solid rgba(46, 204, 113, 0.2) !important;
        border-radius: 12px !important;
    }

    /* Footer */
    .footer {
        text-align: center;
        margin-top: 60px;
        color: rgba(255, 255, 255, 0.3);
        font-size: 0.75rem;
        font-family: 'Inter', sans-serif;
    }
    </style>
    """, unsafe_allow_html=True)

# --- APP LOGIC ---
def process_submission(img_path, caption):
    # Calculate next ID
    count = 0
    if os.path.exists(DATASET_PATH):
        with open(DATASET_PATH, "r", encoding="utf-8") as f:
            count = sum(1 for line in f)

    entry = {
        "id": count,
        "image": img_path,
        "conversations": [
            {
                "from": "human",
                "value": "<image>\nWhat is in this image?"
            },
            {
                "from": "gpt",
                "value": caption
            }
        ]
    }
    
    with open(DATASET_PATH, "a", encoding="utf-8") as f:
        f.write(json.dumps(entry) + "\n")

# --- UI LAYOUT ---
st.markdown("<h1>Vision Archive</h1>", unsafe_allow_html=True)

with st.container():
    st.markdown('<div class="main-container">', unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 1], gap="large")
    
    with col1:
        uploaded_file = st.file_uploader("Select Image", type=["jpg", "jpeg", "png", "webp"])
        if uploaded_file is not None:
            image = Image.open(uploaded_file)
            st.image(image, caption="Current Selection", use_container_width=True)
            
    with col2:
        caption = st.text_area("Description", placeholder="Describe the image content...", height=150)
        submit_btn = st.button("Submit")

    if submit_btn:
        if uploaded_file is not None and caption:
            # Save Image
            file_ext = os.path.splitext(uploaded_file.name)[1]
            unique_filename = f"{uuid.uuid4()}{file_ext}"
            save_path = os.path.join(IMAGE_DIR, unique_filename)
            
            with open(save_path, "wb") as f:
                f.write(uploaded_file.getbuffer())
                
            # Internal Data Update
            process_submission(save_path, caption)
            
            st.success("Submission successfully archived and processed.")
        else:
            st.warning("Please ensure both an image is selected and a description is provided.")

    st.markdown('</div>', unsafe_allow_html=True)

st.markdown('<div class="footer">Secure Vision Data Management System</div>', unsafe_allow_html=True)

