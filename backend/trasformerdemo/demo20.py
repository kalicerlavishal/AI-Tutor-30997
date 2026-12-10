# Attention Scores and Attention Weights
 
 
import torch
import math
from transformers import GPT2Tokenizer, GPT2Model
 
# Load pretrained GPT-2 tokenizer and model
tokenizer = GPT2Tokenizer.from_pretrained("gpt2")
model = GPT2Model.from_pretrained("gpt2")
model.eval()
 
# Accept input from the user
text = input("Enter a sentence: ") or "What is artificial intelligence?"
 
# Tokenize input
inputs = tokenizer(text, return_tensors="pt")
input_ids = inputs["input_ids"]
tokens = tokenizer.convert_ids_to_tokens(input_ids[0])
seq_len = input_ids.shape[1]
 
if seq_len > model.config.n_positions:
    raise ValueError("Input exceeds GPT-2 maximum context length.")
 
# Create position IDs
position_ids = torch.arange(seq_len).unsqueeze(0)
 
with torch.no_grad():
 
    # Obtain token and positional embeddings
    embeddings = model.wte(input_ids) + model.wpe(position_ids)
 
    # Select first Transformer block
    block = model.h[0]
 
    # Apply layer normalization
    hidden_states = block.ln_1(embeddings)
 
    # Generate Q, K and V
    qkv = block.attn.c_attn(hidden_states)
 
    num_heads = model.config.n_head
    head_dim = model.config.n_embd // num_heads
 
    # Reshape and separate Q, K and V
    qkv = qkv.view(1, seq_len, num_heads, 3 * head_dim)
    query, key, value = qkv.split(head_dim, dim=-1)
 
    # Arrange tensors by attention head
    query = query.permute(0, 2, 1, 3)
    key = key.permute(0, 2, 1, 3)
    value = value.permute(0, 2, 1, 3)
 
    # Calculate Q multiplied by transpose of K
    scores = torch.matmul(query, key.transpose(-2, -1))  
 
    # Scale attention scores
    scores = scores / math.sqrt(head_dim)
 
    # Create causal mask
    # casual mask is a triangular matrix that prevents attention to future tokens
    # future tokens means tokens that come after the current token in the sequence
 
    causal_mask = torch.triu(
        torch.ones(seq_len, seq_len, dtype=torch.bool),
        diagonal=1
    )
 
    # Prevent attention to future tokens
    # future tokens are masked by setting their attention scores to negative infinity
    scores = scores.masked_fill(causal_mask, float("-inf"))
 
    # Calculate attention weights using Softmax
    # Attention weights are calculated by applying the softmax function to the attention scores
    # these weights determine how much attention each token should pay to other tokens in the sequence
    # more weight means more attention, less weight means less attention
    attention_weights = torch.softmax(scores, dim=-1)
 
# Display input details
print("\nTokens:", tokens)
print("Token IDs:", input_ids.tolist())
 
# Display attention scores for the first head
print("\nAttention Scores (First Head):")
print(scores[0, 0])
 
# Display attention weights for the first head
print("\nAttention Weights (First Head):")
print(attention_weights[0, 0])
 
# Display tensor dimensions
print("\nAttention Score Shape:", scores.shape)
print("Attention Weight Shape:", attention_weights.shape)