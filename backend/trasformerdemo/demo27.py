# Autoregressive Text Generation Using GPT-2
# Generate a sequence of tokens using the pretrained GPT-2 language model.
 
 
import torch
from transformers import GPT2Tokenizer, GPT2LMHeadModel
 
# Load pretrained GPT-2 tokenizer
tokenizer = GPT2Tokenizer.from_pretrained("gpt2")
 
# Load pretrained GPT-2 language model
model = GPT2LMHeadModel.from_pretrained("gpt2")
 
# Set evaluation mode
model.eval()
 
# Accept input from the user
text = input("Enter a Prompt: ") or "What is artificial intelligence?"
 
# Convert prompt into token IDs
inputs = tokenizer(text, return_tensors="pt")
 
# Display initial tokens
print("\nInput Tokens:")
print(tokenizer.convert_ids_to_tokens(inputs["input_ids"][0]))
 
# Generate 20 new tokens
with torch.no_grad():
    output_ids = model.generate(
        inputs["input_ids"],
        max_new_tokens=20,
        do_sample=False,
        pad_token_id=tokenizer.eos_token_id
    )
 
# Convert generated token IDs into text
generated_text = tokenizer.decode(
    output_ids[0],
    skip_special_tokens=True
)
 
# Display generated text
print("\nGenerated Text:")
print(generated_text)
 
# Display generated token IDs
print("\nGenerated Token IDs:")
print(output_ids.tolist())
 
# Display total token count
print("\nTotal Generated Sequence Tokens:", output_ids.shape[1])