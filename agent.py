import json
import torch
from transformers import AutoTokenizer, AutoModelForCausalLM

from prompts import SYSTEM_PROMPT
from registry import TOOLS

# MODEL_NAME = "microsoft/phi-3-mini-4k-instruct"
MODEL_NAME = "Qwen/Qwen2.5-3B-Instruct"



tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
model = AutoModelForCausalLM.from_pretrained(
    MODEL_NAME,
    torch_dtype=torch.float16,
    device_map="auto", #cpu gpu,
    local_files_only=True
)
model.eval()


def run_agent(user_input: str):
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_input}
    ]

    text = tokenizer.apply_chat_template(
        messages,
        tokenize=False,
        add_generation_prompt=True
    )

    inputs = tokenizer(text, return_tensors="pt").to(model.device)

    with torch.no_grad():
        output = model.generate(
            **inputs,
            max_new_tokens=256,
            do_sample=False,
            pad_token_id=tokenizer.eos_token_id
        )

    response_ids = output[0][len(inputs["input_ids"][0]):]
    raw = tokenizer.decode(response_ids, skip_special_tokens=True).strip()


    print(f"\n[DEBUG RAW MODEL OUTPUT]: {raw}")

    try:
        start = raw.find("{")
        end = raw.rfind("}") + 1
        action = json.loads(raw[start:end])
    except Exception as e:
        return f"Error: Invalid JSON output ({e})"

    tool_name = action.get("tool")
    args = action.get("args", {})

    if tool_name not in TOOLS:
        return f"Error: Unknown tool '{tool_name}'"

    try:
        return TOOLS[tool_name]["func"](**args)
    except Exception as e:
        return f"Tool execution error: {e}"

if __name__ == "__main__":
    print("AI OS Agent ready. Type 'exit' to quit.\n")
    while True:
        user_input = input("You: ")
        if user_input.lower() == "exit":
            break
        result = run_agent(user_input)
        print(f"Agent: {result}\n")
