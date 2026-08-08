# 📄 AI Document Assistant

An AI-powered PDF question-answering and document analysis application built with Python, Streamlit, Google Gemini, and PyPDF.

## 🚀 Overview

AI Document Assistant allows users to upload a PDF and interact with its contents using generative AI.

The application extracts text from the uploaded document and uses Gemini to:

- Answer questions based only on the document
- Summarize the document
- Generate a quiz from the document

## ✨ Features

### 📄 PDF Upload

- Upload PDF documents directly through the application
- Extract text from PDF pages
- Display document page count
- Display extracted character count

### 📋 Document Summarization

Generate a concise summary containing:

- Main topic
- Key points
- Important information
- Overall conclusion, when available

### 🔍 Question Answering

Users can ask questions about the uploaded document.

The AI is instructed to answer using only the information contained in the uploaded document.

If the answer cannot be found in the document, the application informs the user instead of relying on outside knowledge.

### 📝 Quiz Generation

Generate a five-question quiz based on the uploaded document.

Each question includes:

- Four multiple-choice options
- Correct answer
- Short explanation

## 🛠️ Technologies Used

- Python
- Streamlit
- Google Gemini API
- Google GenAI Python SDK
- PyPDF
- python-dotenv

## 📁 Project Structure

```text
AIDocumentAssistant/
│
├── app.py
├── requirements.txt
├── .gitignore
├── README.md
│
└── screenshots/
    ├── main-interface.png
    ├── document-summary.png
    ├── quiz-generation.png
    └── question-answering.png