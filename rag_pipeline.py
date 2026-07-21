import fitz
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os

load_dotenv()

#Parsing
def load_pdf(file_path):
    doc=fitz.open(file_path)
    text=""
    for page in doc:
        text+=page.get_text()

    return text

#Chunking
def chunk_text(text,chunk_size=500):
    chunks=[]

    for i in range(0,len(text),chunk_size):
        chunk=text[i:i+chunk_size]
        chunks.append(chunk)
        
    return chunks

#Embedding
def get_embeddings(chunks):
    embedding_model=HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    embeddings=embedding_model.embed_documents(chunks)

    return(embedding_model,embeddings)

#Vector Indexing
def create_faiss_index(chunks,embeddings,embedding_model):

    faiss_store=FAISS.from_embeddings(list(zip(chunks,embeddings)),embedding_model)

    return faiss_store

#Retrieving Chunks
def retrieve_chunks(query,faiss_store):
    results=faiss_store.similarity_search(query,k=3)
    return results

#Generate Final Answer based on Promt and Chunk
def generate_answer(query,chunks):
    llm = ChatGroq(api_key=os.getenv("GROQ_API_KEY"), model="llama-3.3-70b-versatile", temperature=0.2)

    context="\n".join([chunk.page_content for chunk in chunks])
    messages = [
    {"role": "system", "content": f""" You are a helpful assistant that answers questions strictly based on the provided context.
    Instructions:
    - Answer only using the information in the context given
    - If the answer is not found in the context, say "I don't have enough information in the provided document to answer this question"
    - Be concise and precise
    - Do not make up information

    Answer:"""},
    {"role": "user", "content": f"Context:\n{context}\n\nQuestion:\n{query}"}]   
    
    response=llm.invoke(messages).content

    return response

