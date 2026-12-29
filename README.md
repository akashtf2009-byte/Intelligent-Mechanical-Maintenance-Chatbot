# Intelligent Mechanical Maintenance Chatbot

A beginner-friendly Retrieval-Augmented Generation (RAG) starter project for searching mechanical machine manuals.

## Features
- Upload a text-based PDF manual.
- Extract text from PDF pages.
- Split text into overlapping chunks.
- Create sentence embeddings and a FAISS similarity index.
- Retrieve relevant manual sections for a question.

## Setup (Windows CMD)
```bash
python -m venv venv
venv\\Scripts\\activate
pip install -r requirements.txt
streamlit run app.py
```

The first run downloads the sentence-transformer model and may take a few minutes.

## Current limitation
This starter version retrieves relevant manual sections but does not yet call a generative LLM. The next development phase can add a model provider and grounded answer generation.

## Safety
Use the manual and your organization's procedures. This chatbot is not a substitute for qualified maintenance personnel. Never bypass guards, interlocks, or lockout/tagout procedures.
