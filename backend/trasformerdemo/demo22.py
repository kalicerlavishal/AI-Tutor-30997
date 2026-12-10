# Encoder-Only Self-Attention Using BERT
# Demonstrate bidirectional self-attention using the pretrained BERT model.
 
 
import torch
from transformers import BertTokenizer, BertModel, BertConfig
 
# Load pretrained BERT tokenizer
tokenizer = BertTokenizer.from_pretrained("bert-base-uncased")
 
# Load BERT configuration
config = BertConfig.from_pretrained("bert-base-uncased")
 
# Use eager attention to obtain attention weights
config._attn_implementation = "eager"
 
# Load pretrained BERT model
model = BertModel.from_pretrained(
    "bert-base-uncased",
    config=config
)
 
# Set evaluation mode
model.eval()
 
# Accept input from the user
text = input("Enter a sentence: ") or "What is artificial intelligence?"
 
# Tokenize input
inputs = tokenizer(text, return_tensors="pt")
 
# Extract tokens and token IDs
tokens = tokenizer.convert_ids_to_tokens(inputs["input_ids"][0])
 
print("\nTokens:", tokens)
print("Token IDs:", inputs["input_ids"].tolist())
 
# Perform inference and request attention weights
with torch.no_grad():
    outputs = model(
        **inputs,
        output_attentions=True
    )
 
# Extract attention weights from first encoder layer
attention_weights = outputs.attentions[0]
 
# Display first attention head
print("\nBERT Encoder Attention Weights:")
print(attention_weights[0, 0])
 
# Display attention shape
print("\nAttention Shape:", attention_weights.shape)