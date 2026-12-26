from rag import ask_gemini
import streamlit as st
from pypdf import PdfReader
import re
from collections import Counter
from vector_db import create_db, search_db

st.set_page_config(page_title="Smart PDF Assistant", page_icon="📄", layout="wide")

st.markdown("""
<style>
.main {background: #f7f9fc;}
.block-container {padding-top: 2rem; max-width: 1050px;}
.hero {padding: 26px; border-radius: 18px; background: linear-gradient(120deg,#173b68,#3478b8); color: white;}
.hero h1 {color:white; margin-bottom:6px;}
.hero p {color:#e8f2ff; margin:0;}
.small-note {color:#607080; font-size: 14px;}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="hero"><h1>📄 Smart Document & PDF Q&A Assistant</h1><p>Upload a PDF, explore its content, and ask questions about the document.</p></div>', unsafe_allow_html=True)
st.write("")

with st.sidebar:
    st.header("About this project")
    st.write("This website reads PDF files, extracts page-wise text, finds relevant passages, and prepares answers from the document.")
    st.caption("Privacy: PDF text is processed by this app. Avoid uploading confidential documents.")
    st.divider()
    st.write("**Project flow**")
    st.write("1. Upload PDF")
    st.write("2. Extract text and page numbers")
    st.write("3. Split text into chunks")
    st.write("4. Retrieve relevant passages")
    st.write("5. Display an answer with page references")

def words(text):
    return re.findall(r"[a-zA-Z0-9]+", text.lower())

def split_chunks(pages, size=900, overlap=120):
    chunks = []
    for page_no, text in pages:
        clean = re.sub(r"\s+", " ", text).strip()
        if not clean:
            continue
        start = 0
        while start < len(clean):
            part = clean[start:start+size].strip()
            if part:
                chunks.append({"page": page_no, "text": part})
            start += size - overlap
    return chunks

def score_chunk(question, chunk):
    q = set(words(question))
    c = Counter(words(chunk["text"]))
    return sum(c[w] for w in q)

uploaded = st.file_uploader("Choose a PDF file", type=["pdf"])

if uploaded:
    try:
        reader = PdfReader(uploaded)
        pages = []
        for i, page in enumerate(reader.pages, start=1):
            extracted = page.extract_text() or ""
            pages.append((i, extracted))
        full_text = "\n".join(t for _, t in pages)
        chunks = split_chunks(pages)
        create_db(chunks)

        a, b, c = st.columns(3)
        a.metric("Total pages", len(reader.pages))
        b.metric("Pages with text", sum(bool(t.strip()) for _, t in pages))
        c.metric("Text sections", len(chunks))

        st.success("PDF uploaded and read successfully.")
        with st.expander("Preview extracted text"):
            for page_no, page_text in pages[:3]:
                st.markdown(f"**Page {page_no}**")
                st.write(page_text[:1800] if page_text else "No selectable text found on this page.")

        st.subheader("Ask a question")
        question = st.text_input("Enter your question about this PDF", placeholder="Example: What is the main topic of this document?")
        if question:
            relevant = search_db(question)
            if relevant:
                answer = ask_gemini(question, relevant)
                st.markdown("### Answer")
                st.write(answer)
                st.markdown("### Relevant information")
                for item in relevant:
                    st.markdown(f"**Source: Page {item['page']}**")
                    st.write(item["text"])
            else:
                st.warning("I couldn't find matching information in the extracted text. Try different keywords or check whether this PDF contains selectable text.")

        st.download_button("Download extracted text", data=full_text, file_name="extracted_pdf_text.txt", mime="text/plain")
        st.caption("Note: Scanned/image-only PDFs need OCR. This starter website currently reads text-based PDFs.")
    except Exception as e:
        st.error(f"Could not read this PDF: {e}")
else:
    st.info("Upload a PDF to get started.")
    st.markdown("### What you can do")
    x, y, z = st.columns(3)
    x.markdown("**📚 Read PDFs**\\n\\nExtract text from each page.")
    y.markdown("**🔎 Find information**\\n\\nSearch for relevant passages.")
    z.markdown("**📌 Track sources**\\n\\nSee which page contains each passage.")
