import pdfplumber
from PIL import Image
import pytesseract
import os
from google import genai

def extract_text_from_pdf(pdf_file):
    """
    Extracts text from a PDF file-like object using pdfplumber,
    preserving formatting and newlines.
    """
    text = ""
    try:
        with pdfplumber.open(pdf_file) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
    except Exception as e:
        raise ValueError(f"Failed to parse PDF: {str(e)}")
    
    return text.strip()

def extract_text_from_image(image_file, api_key=None):
    """
    Extracts text from an image file-like object.
    Attempts local OCR via pytesseract first.
    Falls back to Gemini multimodal API if Tesseract is not installed or configured.
    """
    try:
        image = Image.open(image_file)
    except Exception as e:
        raise ValueError(f"Invalid image file: {str(e)}")

    # 1. Try local OCR via pytesseract
    try:
        text = pytesseract.image_to_string(image)
        if text.strip():
            return text.strip()
    except Exception as tesseract_err:
        # Tesseract is likely not installed or not in PATH
        # We will log the error and fall back to Gemini
        print(f"Pytesseract failed or not installed: {tesseract_err}. Falling back to Gemini OCR.")

    # 2. Fallback to Gemini Multimodal OCR
    api_key = api_key or os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError(
            "Local Tesseract OCR is not installed/configured, and GEMINI_API_KEY is not set. "
            "Please provide a GEMINI_API_KEY in your environment to use Gemini cloud OCR."
        )
    
    try:
        client = genai.Client(api_key=api_key)
        # Using gemini-2.5-flash as it is the current standard fast multimodal model
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=[
                image,
                "Extract all readable text from this image exactly as it appears. "
                "Do not summarize or describe the image; only return the extracted text."
            ]
        )
        return response.text.strip()
    except Exception as gemini_err:
        raise RuntimeError(f"OCR failed: Tesseract is not installed and Gemini OCR fallback failed: {str(gemini_err)}")
