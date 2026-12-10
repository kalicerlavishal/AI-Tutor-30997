# demonstrate GPT-2 tokenization, token IDs and attention mask
 
from transformers import AutoTokenizer
 
tokenizer = AutoTokenizer.from_pretrained("gpt2")

 
text = input("Enter a sentence: ") or "What is artificial intelligence?"
#pt means pytorch, we can also use tf for tensorflow tensors
#special tokens means [CLS] [SEP] [PAD] ETC.
 
encoded_input = tokenizer(text,return_tensors="pt",add_special_tokens=True)
 
token_ids = encoded_input["input_ids"]
 
tokens = tokenizer.convert_ids_to_tokens(token_ids[0])
 
# value 1 indicates the actual token and 0 indicates padding token
3 #1 means actual token,we haveto consider during attention
# 0 means padding position [PAD],
attention_mask = encoded_input["attention_mask"]
 
print("Original Sentence:", text)
print("number of tokens:",len(tokens))
print("Tokens:",tokens)
print("Token IDs:", token_ids[0])
print("Attention Mask:", attention_mask[0])