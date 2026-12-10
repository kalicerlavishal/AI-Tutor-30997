# Decoder-Only Causal Self-Attention Using GPT-2
# Demonstrate causal self-attention using pretrained GPT-2.
 
 
import torch
from transformers import GPT2Tokenizer, GPT2Model, GPT2Config
 
# Load pretrained GPT-2 tokenizer
tokenizer = GPT2Tokenizer.from_pretrained("gpt2")
 
# Load GPT-2 configuration
config = GPT2Config.from_pretrained("gpt2")
 
# Use eager attention to obtain attention weights
config._attn_implementation = "eager"
 
# Load pretrained GPT-2 model
model = GPT2Model.from_pretrained(
    "gpt2",
    config=config
)
 
# Set evaluation mode
model.eval()
 
# Accept input from the user
text = input("Enter a sentence: ") or "What is artificial intelligence?"
 
# Tokenize input
inputs = tokenizer(text, return_tensors="pt")
 
# Extract tokens and IDs
tokens = tokenizer.convert_ids_to_tokens(inputs["input_ids"][0])
 
print("\nTokens:", tokens)
print("Token IDs:", inputs["input_ids"].tolist())
 
# Perform inference and request attention weights
with torch.no_grad():
    outputs = model(
        **inputs,
        output_attentions=True
    )
 
# Extract attention weights from first Transformer layer
attention_weights = outputs.attentions[0]
 
# Display first attention head
print("\nGPT-2 Causal Attention Weights:")
print(attention_weights[0, 0])
 
# Display attention shape
print("\nAttention Shape:", attention_weights.shape)
 