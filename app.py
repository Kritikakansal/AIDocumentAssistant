import os

import streamlit as st
from dotenv import load_dotenv
from google import genai
from pypdf import PdfReader


# ==========================================
# LOAD API KEY
# ==========================================

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    st.error("Gemini API key not found.")
    st.stop()

client = genai.Client(api_key=api_key)


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="AI Document Assistant",
    page_icon="📄",
    layout="centered"
)


# ==========================================
# HEADER
# ==========================================

st.title("📄 AI Document Assistant")

st.write(
    "Upload a PDF, summarize it, generate a quiz, "
    "or ask questions about its content using AI."
)

st.divider()


# ==========================================
# PDF UPLOAD
# ==========================================

uploaded_file = st.file_uploader(
    "Upload your PDF",
    type=["pdf"]
)


# ==========================================
# EXTRACT PDF TEXT
# ==========================================

document_text = ""

if uploaded_file is not None:

    try:

        reader = PdfReader(uploaded_file)

        for page in reader.pages:

            text = page.extract_text()

            if text:
                document_text += text + "\n"

        if document_text.strip():

            st.success("PDF uploaded successfully!")

            col1, col2 = st.columns(2)

            with col1:
                st.metric(
                    "Pages",
                    len(reader.pages)
                )

            with col2:
                st.metric(
                    "Characters",
                    len(document_text)
                )

        else:

            st.warning(
                "No readable text was found in this PDF."
            )

    except Exception as e:

        st.error("Unable to read this PDF.")
        st.exception(e)


# ==========================================
# DOCUMENT SUMMARY
# ==========================================

if document_text.strip():

    st.subheader("📋 Document Summary")

    if st.button("📋 Summarize Document"):

        summary_prompt = f"""
You are an AI document assistant.

Summarize the following document using ONLY the
information contained in the document.

DOCUMENT:
----------------
{document_text}
----------------

Create a clear and useful summary.

Include:
- Main topic
- Key points
- Important findings or information
- Overall conclusion, if present

Do not add information from outside the document.
"""

        with st.spinner("Summarizing the document..."):

            try:

                response = client.models.generate_content(
                    model="gemini-3.6-flash",
                    contents=summary_prompt
                )

                st.markdown(response.text)

            except Exception as e:

                st.error(
                    "Something went wrong while creating the summary."
                )

                st.exception(e)


# ==========================================
# QUIZ GENERATOR
# ==========================================

if document_text.strip():

    st.divider()

    st.subheader("📝 Generate Quiz")

    st.write(
        "Generate five questions based only on your uploaded document."
    )

    if st.button("📝 Generate Quiz"):

        quiz_prompt = f"""
You are an AI document assistant.

Create a short quiz using ONLY the information
contained in the uploaded document.

DOCUMENT:
----------------
{document_text}
----------------

Create exactly 5 questions.

For each question:
1. Write the question.
2. Provide four options labeled A, B, C, and D.
3. Clearly identify the correct answer.
4. Give a one-sentence explanation.

Do not use information that is not present in the document.
"""

        with st.spinner("Creating your quiz..."):

            try:

                response = client.models.generate_content(
                    model="gemini-3.6-flash",
                    contents=quiz_prompt
                )

                quiz = response.text

                st.markdown(quiz)

            except Exception as e:

                st.error(
                    "Something went wrong while creating the quiz."
                )

                st.exception(e)


# ==========================================
# QUESTION SECTION
# ==========================================

if document_text.strip():

    st.divider()

    st.subheader("🔍 Ask Questions")

    question = st.text_input(
        "Ask a question about your document",
        placeholder="Example: What are the main points of this document?"
    )


    # ==========================================
    # ASK GEMINI
    # ==========================================

    if st.button("🔍 Ask Question"):

        if not question.strip():

            st.warning(
                "Please enter a question."
            )

        else:

            question_prompt = f"""
You are an AI document assistant.

Answer the user's question using ONLY the information
provided in the uploaded document.

If the answer cannot be found in the document,
clearly say that the information is not available
in the uploaded document.

Do not use outside knowledge.

DOCUMENT CONTENT:
----------------
{document_text}
----------------

USER QUESTION:
{question}

Give a clear and concise answer.
"""

            with st.spinner(
                "Reading the document and finding the answer..."
            ):

                try:

                    response = client.models.generate_content(
                        model="gemini-3.6-flash",
                        contents=question_prompt
                    )

                    answer = response.text

                    st.divider()

                    st.subheader("💡 Answer")

                    st.markdown(answer)

                except Exception as e:

                    st.error(
                        "Something went wrong while asking Gemini."
                    )

                    st.exception(e)