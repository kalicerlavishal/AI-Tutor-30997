# Logits Calculation for Next-Token Prediction
# Obtain the actual logits produced by pretrained GPT-2 for predicting the next token.
 
 
import torch
from transformers import GPT2Tokenizer, GPT2LMHeadModel
 
# Load pretrained GPT-2 tokenizer
tokenizer = GPT2Tokenizer.from_pretrained("gpt2")
 
# Load pretrained GPT-2 language model
model = GPT2LMHeadModel.from_pretrained("gpt2")
 
# Set evaluation mode
model.eval()
 
# Accept input from the user
text = input("Enter a sentence: ") or "What is artificial intelligence?"
 
# Tokenize input
inputs = tokenizer(text, return_tensors="pt")
input_ids = inputs["input_ids"]
 
# Extract tokens
tokens = tokenizer.convert_ids_to_tokens(input_ids[0])
 
print("\nTokens:", tokens)
print("Token IDs:", input_ids.tolist())
 
# Perform inference
with torch.no_grad():
    outputs = model(**inputs)
 
# Extract logits
logits = outputs.logits
 
# Select logits from the final input position
next_token_logits = logits[0, -1, :]
 
# Display logits for the final position
print("\nFirst 10 Logit Values:")
print(next_token_logits[:10])
 
# GPT-2 produces one logit for each token in the vocubulary.
# its vocabulary size is 50257, so the logits tensor has shape (50257,)
 
# Display complete tensor dimensions
print("\nComplete Logits Shape:", logits.shape)
print("Final Position Logits Shape:", next_token_logits.shape)