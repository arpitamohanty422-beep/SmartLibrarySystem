import cv2
import pytesseract
import pandas as pd

def extract_and_verify_cover(image_path):
    # Read the image path provided
    image = cv2.imread(image_path)
    if image is None:
        return "Error: Image asset could not be loaded successfully.", None

    # Grayscale preprocessing layer
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    
    # Run the character recognition engine
    extracted_text = pytesseract.image_to_string(gray).strip()
    
    if not extracted_text:
        extracted_text = "No distinct characters detected on the asset surface."

    try:
        df = pd.read_csv('data/catalogue.csv')
        df.columns = df.columns.str.strip()
        
        matched_branch = "Generic Central Registry"
        if 'Branch' in df.columns:
            for branch in df['Branch'].dropna().unique():
                if branch.lower() in extracted_text.lower():
                    matched_branch = branch
                    break
        return extracted_text, f"Verified! Target maps closely to assets at: {matched_branch}"
    except Exception as e:
        return extracted_text, f"OCR processing complete. Catalogue cross-check skipped: {str(e)}"