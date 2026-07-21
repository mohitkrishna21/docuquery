# DocuQuery — Chat with your PDF

Upload any PDF and ask questions. Get precise, context-grounded answers powered by a full RAG pipeline.

## Demo
![demo](demo.png)

## About
DocuQuery implements a Retrieval-Augmented Generation (RAG) pipeline that enables semantic search over any PDF document. Instead of relying on LLM memorization, it retrieves the most relevant chunks from the document and grounds the answer strictly in the source content — eliminating hallucination.

## Tech Stack
- FastAPI — REST API backend
- LangChain — RAG pipeline orchestration
- FAISS — Vector similarity search
- HuggingFace Embeddings (all-MiniLM-L6-v2) — Text embeddings
- Groq API (LLaMA 3.3-70b-versatile) — Answer generation
- Gradio — Frontend UI
- PyMuPDF — PDF text extraction

## How It Works
- PDF is uploaded and text is extracted page by page
- Text is split into 500-character chunks
- Each chunk is embedded using sentence transformers and stored in a FAISS index
- User question is embedded and matched against the index via similarity search
- Top 3 relevant chunks are passed to the LLM with a strict context-only prompt
- Answer is returned grounded in the document content

## Run Locally
```bash
git clone https://github.com/mohitkrishna21/docuquery.git
cd docuquery
pip install -r requirements.txt
```
Add your `GROQ_API_KEY` to a `.env` file:

Start the backend:
```bash
uvicorn app:app --reload
```
Start the UI:
```bash
python ui.py
```

## License
MIT
