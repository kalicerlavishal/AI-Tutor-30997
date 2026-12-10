# token embeddings and positional embeddings are summed to produce the input to the transformer
 
import torch
from transformers import GPT2Tokenizer, GPT2Model
 
# Load the pretrained GPT-2 tokenizer
tokenizer = GPT2Tokenizer.from_pretrained("gpt2")
 
# Load the pretrained GPT-2 model
model = GPT2Model.from_pretrained("gpt2")
 
# Set the model to evaluation mode
model.eval()
 
# Accept input from the user
text = input("Enter a sentence: ") or "What is artificial intelligence?"
 
# Convert the input sentence into token IDs
inputs = tokenizer(text, return_tensors="pt",add_special_tokens=True)
 
# Extract token IDs
input_ids = inputs["input_ids"]
 
# Get the actual tokens
tokens = tokenizer.convert_ids_to_tokens(input_ids[0])
 
# Display tokens and token IDs
print("\nOriginal Sentence:", text)
print("Number of Tokens:", len(tokens))
print("\nTokens:", tokens)
print("Token IDs:", input_ids.tolist())
 
# Disable gradient calculation because we are only performing inference
with torch.no_grad():
    # Obtain token embeddings
    token_embeddings = model.wte(input_ids)
 
    # Obtain positional embeddings
    position_ids = torch.arange(input_ids.shape[1]).unsqueeze(0)
    position_embeddings = model.wpe(position_ids)
 
    # Combine token and positional embeddings
    embeddings = token_embeddings + position_embeddings
 
# Display the first 5 tokens and first 4 dimensions
print("\nToken Embeddings (first 5 x 4):")
print(token_embeddings[0, :5, :4])
 
print("\nPositional Embeddings (first 5 x 4):")
print(position_embeddings[0, :5, :4])
 
print("\nCombined Embeddings (first 5 x 4):")
print(embeddings[0, :5, :4])