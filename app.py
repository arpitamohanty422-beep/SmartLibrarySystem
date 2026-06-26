import streamlit as st
import os
from src.vision_module import extract_and_verify_cover
from src.rag_module import answer_library_query
from src.ml_module import train_demand_model, predict_demand

# Page configurations
st.set_page_config(page_title="Smart Library Assistant Portal", layout="wide")
st.title("📚 Smart Library Assistant AI Dashboard")
st.write("---")

# Sidebar navigation structure
st.sidebar.header("Control Panel Navigation")
app_mode = st.sidebar.selectbox(
    "Choose Core Operational Module", 
    [
        "1. Book Cover Scanning Pipeline (CV)", 
        "2. Restricted Knowledge Domain QA (RAG)", 
        "3. Resource Volume Predictor Engine (ML)"
    ]
)

# ---------------- MODULE 1: COMPUTER VISION (OCR) ----------------
if app_mode == "1. Book Cover Scanning Pipeline (CV)":
    st.header("🔍 Computer Vision Text Recognition Layer")
    st.info("Upload a cover snapshot asset below to simulate scanning a physical book item.")
    
    uploaded_image = st.file_uploader("Upload Scanned Book Cover Layout Matrix", type=["jpg", "jpeg", "png"])
    
    if uploaded_image:
        temp_path = "temp_capture_array.png"
        with open(temp_path, "wb") as f:
            f.write(uploaded_image.getbuffer())
        
        c1, c2 = st.columns(2)
        with c1:
            st.image(uploaded_image, caption="Uploaded Target Cover Asset", use_container_width=True)
        with c2:
            with st.spinner("Executing structural OCR scanning routines..."):
                extracted, confirmation = extract_and_verify_cover(temp_path)
                st.subheader("Recognized Text Values:")
                st.code(extracted)
                st.success(confirmation)
        
        # Clean up temporary scan asset file
        if os.path.exists(temp_path):
            os.remove(temp_path)

# ---------------- MODULE 2: RAG KNOWLEDGE SYSTEM ----------------
elif app_mode == "2. Restricted Knowledge Domain QA (RAG)":
    st.header("🧠 Document-Grounded Context Retrieval Interface")
    st.write("Submit specific queries to match directly against internal knowledge parameters inside `data/documents/`.")
    
    query = st.text_input("Submit query parameters evaluated against internal knowledge records:")
    if query:
        with st.spinner("Extracting localized reference vector configurations..."):
            ans = answer_library_query(query)
            st.markdown(ans)

# ---------------- MODULE 3: MACHINE LEARNING FORECASTING ----------------
elif app_mode == "3. Resource Volume Predictor Engine (ML)":
    st.header("📈 Enterprise Asset & Demand Estimation Platform")
    st.write("Train models dynamically using baseline tabular CSV registries to estimate resource boundaries.")
    
    if st.button("Initialize Machine Learning Estimation Fit Matrix"):
        with st.spinner("Processing structural coefficient evaluations via Random Forest..."):
            status_msg = train_demand_model()
            st.success(status_msg)
            
    st.write("---")
    st.subheader("Live Operational Matrix Inference Calculation")
    p1 = st.number_input("Operational Asset Dimension Parameters (e.g., Target Square Footage):", value=4500)
    p2 = st.number_input("Demographic Reach Target Dimensions (e.g., Active Serving Customer Group):", value=10000)
    
    if st.button("Run Analytical Evaluation Engine"):
        outcome = predict_demand([p1, p2])
        if isinstance(outcome, str):
            st.error(outcome)
        else:
            st.metric(label="Target Inventory Unit Supply Allocation Recommendations", value=f"{int(outcome)} items")