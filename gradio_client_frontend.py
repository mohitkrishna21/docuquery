import gradio as gr
import requests

UPLOAD_URL = "http://127.0.0.1:8000/upload"
ASK_URL = "http://127.0.0.1:8000/ask"

def upload_pdf(file):
    response = requests.post(UPLOAD_URL, files={"file": open(file.name, "rb")})
    message = response.json()["message"]

    return message


def ask_question(question):
    answer = requests.post(ASK_URL, json={"question": question})

    return answer.json()["answer"]


with gr.Blocks() as demo:
    with gr.Row():
        with gr.Column(scale=1):
            pass
        with gr.Column():
            gr.Markdown("<h1 style='text-align:center'>DocuQuery — Chat with your PDF</h1>")
            input_pdf = gr.File(label="Upload Your PDF Here")
            upload_output = gr.Textbox(label="Upload Status")
            upload_btn = gr.Button("Upload")
        with gr.Column(scale=1):
            pass

    with gr.Row():
        with gr.Column():
            question_input = gr.Textbox(label="Ask Any Question From PDF")
            ask_btn = gr.Button("Get Answer")

        with gr.Column():
            answer_output = gr.Textbox(label="Here Is Your Answer")

    upload_btn.click(upload_pdf, inputs=input_pdf, outputs=upload_output)
    ask_btn.click(ask_question, inputs=question_input, outputs=answer_output)

demo.launch(share=True)