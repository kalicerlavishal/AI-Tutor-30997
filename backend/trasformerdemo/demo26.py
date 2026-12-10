# Softmax and Next-Token Probability Calculation
# Convert logits into probabilities using Softmax and identify the top five next-token candidates and greedy decoding for next-token prediction.
 
 
import torch
from transformers import GPT2Tokenizer, GPT2LMHeadModel
 
# Step 1: Load pretrained GPT-2 tokenizer
tokenizer = GPT2Tokenizer.from_pretrained("gpt2")
 
# Step 2: Load pretrained GPT-2 language model
model = GPT2LMHeadModel.from_pretrained("gpt2")
 
# Step 3: Set evaluation mode
model.eval()
 
# Accept input from the user
text = input("Enter a sentence: ") or "What is artificial intelligence?"
 
# Step 5: Convert input into token IDs
inputs = tokenizer(text, return_tensors="pt")
input_ids = inputs["input_ids"]
 
# Step 6: Display input tokens and IDs
tokens = tokenizer.convert_ids_to_tokens(input_ids[0])
 
print("\nInput Sentence:", text)
print("Tokens:", tokens)
print("Token IDs:", input_ids.tolist())
 
# Step 7: Perform inference
with torch.no_grad():
    outputs = model(**inputs)
 
# Step 8: Extract logits from the final input position
logits = outputs.logits[0, -1, :]
 
# Step 9: Apply Softmax to convert logits into probabilities
probabilities = torch.softmax(logits, dim=-1)
 
# Step 10: Display top 5 next-token candidates
top_probabilities, top_token_ids = torch.topk(probabilities, 5)
 
print("\n--- TOP 5 NEXT-TOKEN PROBABILITIES ---")
 
for token_id, probability in zip(top_token_ids, top_probabilities):
 
    predicted_token = tokenizer.decode([token_id.item()])
 
    print(predicted_token, ":", probability.item())
 
# Step 11: Greedy Decoding
# Select the token having the highest probability
greedy_token_id = torch.argmax(probabilities)
 
# Convert the selected token ID into text
greedy_token = tokenizer.decode([greedy_token_id.item()])
 
print("\n--- GREEDY DECODING ---")
print("Selected Token:", greedy_token)
print("Token ID:", greedy_token_id.item())
print("Probability:", probabilities[greedy_token_id].item())
 
# Step 12: Top-K Sampling
# Select the top 5 highest logits
k = 5
top_k_logits, top_k_token_ids = torch.topk(logits, k)
 
# Apply Softmax only to the selected top K logits
top_k_probabilities = torch.softmax(top_k_logits, dim=-1)
 
print("\n--- TOP-K CANDIDATES ---")
 
for token_id, probability in zip(top_k_token_ids, top_k_probabilities):
 
    candidate = tokenizer.decode([token_id.item()])
 
    print(candidate, ":", probability.item())
 
# Step 13: Randomly select one token from the top K candidates
selected_index = torch.multinomial(top_k_probabilities, num_samples=1)
 
# Get the selected token ID
top_k_selected_id = top_k_token_ids[selected_index].item()
 
# Convert selected token ID into text
top_k_selected_token = tokenizer.decode([top_k_selected_id])
 
print("\n--- TOP-K SAMPLING RESULT ---")
print("Selected Token:", top_k_selected_token)
print("Token ID:", top_k_selected_id)
 
# Step 14: Display probability sum
print("\nSum of All Vocabulary Probabilities:", probabilities.sum().item())
print("Sum of Top-K Probabilities:", top_k_probabilities.sum().item())