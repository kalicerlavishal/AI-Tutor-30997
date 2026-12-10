# Calculate the attention output by multiplying attention weights with Value and combining all attention heads
 
# O (output project matrix) = Attention weights * Value
 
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
 
    # Obtain combined embeddings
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
 
    # Calculate attention scores
    scores = torch.matmul(query, key.transpose(-2, -1))
 
    # Scale attention scores
    scores = scores / math.sqrt(head_dim)
 
    # Create causal mask
    causal_mask = torch.triu(
        torch.ones(seq_len, seq_len, dtype=torch.bool),
        diagonal=1
    )
 
    # Apply causal mask
    scores = scores.masked_fill(causal_mask, float("-inf"))
 
    # Calculate attention weights
    attention_weights = torch.softmax(scores, dim=-1)
 
    # Multiply attention weights with Value
    attention_output = torch.matmul(attention_weights, value)
 
    # Rearrange attention output
    attention_output = attention_output.transpose(1, 2).contiguous()
 
    # Combine all attention heads
    attention_output = attention_output.view(
        1, seq_len, model.config.n_embd
    )
 
    # Apply pretrained output projection
    attention_output = block.attn.c_proj(attention_output)
 
# Display input tokens
print("\nTokens:", tokens)
 
# Display attention weights for the first head
print("\nAttention Weights (First Head):")
print(attention_weights[0, 0])
 
# Display attention output
print("\nAttention Output (First 5 x 4):")
print(attention_output[0, :5, :4])
 
# Display output shape
print("\nAttention Output Shape:", attention_output.shape)