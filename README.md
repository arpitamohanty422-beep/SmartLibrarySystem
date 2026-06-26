# 📚 Smart Library Assistant AI Dashboard

An advanced, multi-modal engineering workspace integrating **Computer Vision (OCR)**, **Retrieval-Augmented Generation (RAG)**, and **Machine Learning Predictive Regressors** into a unified Streamlit-driven analytics interface for modern library automation systems.

---

## 🛠️ System Architecture & Modules

The application is split into three core algorithmic layers:

### 1. Computer Vision (CV) Cover Scanner
* **Pipeline:** Core image transformation matrix processing via OpenCV (`cv2`) paired with Tesseract OCR engine parsing algorithms.
* **Functionality:** Processes structural book text extractions from optical streams or file uploads and validates metadata integrity against baseline inventory records.

### 2. Retrieval-Augmented Generation (RAG) System
* **Pipeline:** Local document contextual reference locator.
* **Functionality:** Scans internal organizational policy maps (`data/documents/`) using keyword vector filtering matrices to supply localized operations context directly to automated verification prompts.

### 3. Machine Learning Capacity Predictor Engine
* **Algorithm:** Scikit-Learn `RandomForestRegressor` ensemble equations tracking resource load indicators.
* **Functionality:** Fits facility metrics (e.g., active regional population pools, physical real estate layout spaces) to predict optimal targets for book deployment allocation limits.

---

## 📁 Repository Directory Workspace Structuring

```text
smart_library_assistant/
│
├── data/
│   ├── documents/               # Internal text policy logs grounded for RAG parsing
│   ├── borrowing_history.csv    # Capacity load baseline metrics mapping
│   └── catalogue.csv            # Central identity registry logs
│
├── models/
│   └── demand_predictor.pkl     # Auto-generated serialized Random Forest model array
│
├── src/
│   ├── __init__.py              # System tracking module initialization configuration
│   ├── vision_module.py         # OpenCV image transforms and Tesseract configuration
│   ├── rag_module.py            # Local document contextual engine loops
│   └── ml_module.py             # Random Forest training and inference execution routines
│
├── app.py                       # Main multi-tab Streamlit dashboard viewport routing layout
├── requirements.txt             # Project library dependency compilation schema
└── README.md                    # Core project presentation matrix documentation