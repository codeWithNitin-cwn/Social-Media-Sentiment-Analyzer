# Social Media Content Analyzer

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://social-media-sentiment-analyzer-2awrjigjk5ksot5ktrmu8u.streamlit.app/)

A Streamlit application that extracts text from draft documents (PDFs, images) and provides AI-powered social media engagement analysis and optimization recommendations.

🚀 **Live Demo**: [social-media-sentiment-analyzer-2awrjigjk5ksot5ktrmu8u.streamlit.app](https://social-media-sentiment-analyzer-2awrjigjk5ksot5ktrmu8u.streamlit.app/)

## Features
- **File Upload**: Supports drag-and-drop or file selection for PDF and images (`.png`, `.jpg`, `.jpeg`).
- **Text Extraction**:
  - **PDFs**: Extracted using `pdfplumber` to preserve structure, layout, and spacing.
  - **Images**: Local OCR attempted via `pytesseract`. If Tesseract is not installed or configured, it automatically falls back to **Gemini multimodal API transcription**, ensuring seamless out-of-the-box execution.
- **AI Engagement Analysis**: Generates:
  - Engagement Score (1-10) with visual feedback.
  - Sentiment analysis (Positive, Neutral, Negative).
  - List of key draft strengths.
  - List of actionable improvement recommendations (format, hook, hashtags).
  - An optimized ready-to-publish rewrite of the post.

---

## Getting Started

### 1. Prerequisites
- Python 3.9 or higher installed.
- (Optional) [Tesseract OCR](https://github.com/UB-Mannheim/tesseract/wiki) installed on your system if you want local image parsing. If not installed, the app will automatically fall back to Google Gemini Cloud OCR.

### 2. Installation
Clone the repository (or extract the folder) and install the dependencies:
```bash
pip install -r requirements.txt
```

### 3. Running the App
Run the Streamlit application:
```bash
streamlit run app.py
```
This will open the application in your default browser at `http://localhost:8501`.

### 4. API Configuration
To run the analysis, you need a Google Gemini API Key:
1. Get a free API key from [Google AI Studio](https://aistudio.google.com/).
2. You can either enter the key directly in the sidebar input field of the application.
3. Or, set it as an environment variable in your terminal before running the app:
   - **Windows (CMD)**: `set GEMINI_API_KEY=your_api_key_here`
   - **Windows (PowerShell)**: `$env:GEMINI_API_KEY="your_api_key_here"`
   - **macOS/Linux**: `export GEMINI_API_KEY="your_api_key_here"`

---

## Approach Write-Up (200 Words Max)

To deliver a robust solution within the 8-hour constraint, I chose a Python-based stack using **Streamlit** for a unified frontend/backend, ensuring high-speed development and deployment.

For **Text Extraction**, I implemented a dual-path pipeline:
1. **PDFs**: Parsed using `pdfplumber` to extract text while maintaining layout and line structures.
2. **Images**: Processed via the **Google Gemini multimodal API** instead of local Tesseract binaries. Sending images directly to the LLM bypasses complex OCR server-side binary dependencies, ensuring clean, cloud-native deployment.

For **Engagement Analysis**, the extracted text is processed by `gemini-1.5-flash` with a tailored prompt. The model returns structured JSON data containing an engagement score, sentiment, constructive recommendations, and an optimized revision.

The UI includes visual loading states (`st.spinner`), robust try-except error handling for API/file limits, and a side-by-side comparison of the original text and the AI's optimized suggestion.

**Key Decisions**: Prioritized Streamlit for rapid UI prototyping to allocate more time to prompt engineering and extraction accuracy, and leveraged multimodal LLM capabilities to streamline the OCR pipeline.
