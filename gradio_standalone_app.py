import gradio as gr
from rag_pipeline import load_pdf, chunk_text, get_embeddings, create_faiss_index, retrieve_chunks, generate_answer

faiss_store=None
def upload_pdf(file):
    global faiss_store
    text=load_pdf(file.name)
    chunks=chunk_text(text)
    embedding_model,embeddings=get_embeddings(chunks)
    faiss_store=create_faiss_index(chunks,embeddings,embedding_model)

    return "PDF uploaded and indexed successfully"


def ask_question(question):
    global faiss_store
    if faiss_store==None:
        return "No PDF Uploaded Yet"

    retrieved_chunks=retrieve_chunks(question,faiss_store)
    answer=generate_answer(question,retrieved_chunks)
    
    return answer


with gr.Blocks() as demo:
    with gr.Row():
        with gr.Column(scale=1):
            pass
        with gr.Column():
            gr.Markdown("<h1 style='text-align:center'>DocuQuery — Chat with your PDF</h1>")
            input_pdf=gr.File(label="Upload Your PDF Here")
            upload_output=gr.Textbox(label="Upload Status")
            upload_btn=gr.Button("Upload")
        with gr.Column(scale=1):
            pass
    
    with gr.Row():
        with gr.Column():
            question_input=gr.Textbox(label="Ask Any Question From PDF")
            ask_btn=gr.Button("Get Answer")

        with gr.Column():
            answer_output=gr.Textbox(label="Here Is Your Answer")

    upload_btn.click(upload_pdf, inputs=input_pdf, outputs=upload_output)
    ask_btn.click(ask_question, inputs=question_input, outputs=answer_output)

demo.launch(server_name="0.0.0.0", server_port=7860)

