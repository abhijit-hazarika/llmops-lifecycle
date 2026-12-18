
import os
import time
import torch
from transformers import AutoTokenizer, AutoModelForCausalLM
from dotenv import load_dotenv

load_dotenv()

MODEL_NAME = os.getenv(
    "MODEL_NAME",
    "Qwen/Qwen2.5-0.5B-Instruct"
)

print(f"Loading model: {MODEL_NAME}")

tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)

model = AutoModelForCausalLM.from_pretrained(
    MODEL_NAME,
    torch_dtype=torch.float32
)

model.to("cpu")
model.eval()

print("Model loaded successfully")


def generate_response(
    prompt: str,
    max_new_tokens: int = 150,
    temperature: float = 0.7
):
    start_time = time.perf_counter()

    messages = [
        {
            "role": "system",
            "content": (
                "You are a supportive and empathetic AI assistant. "
                "Provide kind, respectful and encouraging responses. "
                "Do not diagnose medical or mental health conditions "
                "or prescribe medication. "
                "Encourage professional support when appropriate. "
                "If someone indicates immediate danger, encourage "
                "contacting emergency services and a trusted person."
            )
        },
        {
            "role": "user",
            "content": prompt
        }
    ]

    formatted_prompt = tokenizer.apply_chat_template(
        messages,
        tokenize=False,
        add_generation_prompt=True
    )

    inputs = tokenizer(
        formatted_prompt,
        return_tensors="pt",
        add_special_tokens=False
    )

    input_tokens = inputs["input_ids"].shape[1]

    with torch.inference_mode():
        outputs = model.generate(
            **inputs,
            max_new_tokens=max_new_tokens,
            temperature=temperature,
            do_sample=True,
            pad_token_id=tokenizer.eos_token_id
        )

    generated_tokens = outputs[0][input_tokens:]

    response = tokenizer.decode(
        generated_tokens,
        skip_special_tokens=True
    )

    output_tokens = len(generated_tokens)

    latency = round(
        time.perf_counter() - start_time, 3
    )

    return {
        "response": response,
        "input_tokens": input_tokens,
        "output_tokens": output_tokens,
        "total_tokens": input_tokens + output_tokens,
        "latency_seconds": latency,
        "model": MODEL_NAME
    }


if __name__ == "__main__":
    result = generate_response(
        "I am feeling overwhelmed with my workload."
    )

    print(result)
