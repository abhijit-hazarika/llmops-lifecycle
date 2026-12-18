import os
import gradio as gr
import requests

API_URL = os.getenv(
    "API_URL",
    "http://127.0.0.1:8000"
)


def generate(prompt, max_new_tokens, temperature):

    if not prompt.strip():
        return "Please enter a message.", {}

    try:

        response = requests.post(
            f"{API_URL}/generate",
            json={
                "prompt": prompt,
                "max_new_tokens": int(max_new_tokens),
                "temperature": temperature
            },
            timeout=300
        )

        response.raise_for_status()

        result = response.json()

        metrics = {
            "Model": result["model"],
            "Input Tokens": result["input_tokens"],
            "Output Tokens": result["output_tokens"],
            "Total Tokens": result["total_tokens"],
            "Inference Latency (seconds)": result["latency_seconds"],
            "Request Latency (seconds)": result["request_latency_seconds"]
        }

        return result["response"], metrics

    except requests.exceptions.RequestException:

        return "Unable to generate a response. Please try again.", {}


def submit_feedback(rating):

    try:

        response = requests.post(
            f"{API_URL}/feedback",
            json={"rating": int(rating)},
            timeout=30
        )

        response.raise_for_status()

        return "Thank you! Your feedback has been recorded."

    except requests.exceptions.RequestException:

        return "Unable to submit feedback."


with gr.Blocks(title="LLMOps Support Assistant") as demo:

    gr.Markdown("# AI-Powered Support Assistant")

    gr.Markdown(
        "An educational LLMOps prototype powered by "
        "Hugging Face, FastAPI, Gradio and Weights & Biases."
    )

    gr.Markdown(
        "**Disclaimer:** This application is not a substitute "
        "for professional mental health care. "
        "Please do not enter sensitive personal information."
    )

    with gr.Row():

        with gr.Column():

            prompt = gr.Textbox(
                label="Your Message",
                placeholder="Enter your message here...",
                lines=5
            )

            max_tokens = gr.Slider(
                minimum=10,
                maximum=300,
                value=150,
                step=10,
                label="Maximum Output Tokens"
            )

            temperature = gr.Slider(
                minimum=0.1,
                maximum=1.5,
                value=0.7,
                step=0.1,
                label="Temperature"
            )

            generate_button = gr.Button(
                "Generate Response",
                variant="primary"
            )

        with gr.Column():

            output = gr.Textbox(
                label="AI Response",
                lines=10,
                interactive=False
            )

            metrics = gr.JSON(
                label="Performance Metrics"
            )

    gr.Markdown("## User Feedback")

    rating = gr.Slider(
        minimum=1,
        maximum=5,
        value=3,
        step=1,
        label="Rate the Response (1 = Poor, 5 = Excellent)"
    )

    feedback_button = gr.Button("Submit Feedback")

    feedback_status = gr.Textbox(
        label="Feedback Status",
        interactive=False
    )

    generate_button.click(
        fn=generate,
        inputs=[prompt, max_tokens, temperature],
        outputs=[output, metrics]
    )

    feedback_button.click(
        fn=submit_feedback,
        inputs=rating,
        outputs=feedback_status
    )


if __name__ == "__main__":

    demo.launch(
        server_name="0.0.0.0",
        server_port=7860,
        share=False
    )