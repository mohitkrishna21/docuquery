from fastapi import FastAPI,UploadFile,File
from pydantic import BaseModel
from rag_pipeline import load_pdf,chunk_text,get_embeddings,create_faiss_index,generate_answer,retrieve_chunks

faiss_store=None

app=FastAPI()

class QuestionRequest(BaseModel):
    question:str #declares question as type str

@app.post("/upload")
async def upload_pdf(file:UploadFile=File(...)):
    global faiss_store
    
    with open("temp.pdf","wb") as temp_file:
        temp_file.write(await file.read())

    text=load_pdf("temp.pdf")
    chunks=chunk_text(text)
    embedding_model, embeddings = get_embeddings(chunks)
    faiss_store=create_faiss_index(chunks,embeddings,embedding_model)

    return {"message": "PDF uploaded and indexed successfully"}

@app.post("/ask")
async def ask_question(request:QuestionRequest):
    if faiss_store==None:
        return {"error": "No PDF uploaded yet"}
    
    retrieved_chunks=retrieve_chunks(request.question,faiss_store)
    answer=generate_answer(request.question,retrieved_chunks)

    return {"answer":answer}
