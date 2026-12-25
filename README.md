# Smart Document & PDF Q&A Assistant

A beginner-friendly web app that uploads a PDF, extracts page-wise text, counts pages, retrieves relevant passages, and shows page references.

## Run the website on your computer

1. Install Python 3.10 or newer.
2. Extract this ZIP file.
3. Open Terminal / Command Prompt inside this folder.
4. Install the packages:

   ```bash
   pip install -r requirements.txt
   ```

5. Start the website:

   ```bash
   streamlit run app.py
   ```

6. The app opens in your browser (usually at `http://localhost:8501`).

## Features
- PDF upload
- Total page count
- Page-wise text extraction
- Text preview
- Keyword-based retrieval of relevant passages
- Page number references
- Download extracted text

## Important
This is a working starter website, not a full generative-AI RAG system yet. It uses keyword matching to retrieve passages. Scanned PDFs need OCR. The website runs locally on your computer; it is not automatically published on the internet.
