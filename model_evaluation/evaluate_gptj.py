import os
from transformers import AutoModelForCausalLM, AutoTokenizer
import torch

# Load GPT-J model and tokenizer
model_name = "EleutherAI/gpt-j-6B"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForCausalLM.from_pretrained(model_name, torch_dtype=torch.float16, revision="float16", use_cache=True)
model.eval()

def generate_prompt(code_snippet):
    prompt = (f"""Analyze the following Python code and generate conceptual questions """
              f"""to assess student understanding without giving direct solutions:\n\n{code_snippet}\n\nQuestions:""" )
    inputs = tokenizer(prompt, return_tensors="pt")
    with torch.no_grad():
        outputs = model.generate(**inputs, max_length=256, do_sample=True, top_p=0.95, top_k=50)
    result = tokenizer.decode(outputs[0], skip_special_tokens=True)
    # Extract only generated questions part
    questions = result.split("Questions:")[-1].strip()
    return questions

def main():
    input_folder = "sample_inputs"
    output_file = "generated_prompts.txt"
    with open(output_file, "w") as out_f:
        for filename in os.listdir(input_folder):
            if filename.endswith(".py"):
                with open(os.path.join(input_folder, filename), "r") as f:
                    code = f.read()
                questions = generate_prompt(code)
                out_f.write(f"File: {filename}\n")
                out_f.write(questions + "\n\n")
    print(f"Prompts generated and saved to {output_file}")

if __name__ == "__main__":
    main()
