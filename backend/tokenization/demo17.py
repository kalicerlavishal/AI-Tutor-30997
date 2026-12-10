#input/output token budget and API cost calcualtion

# input/output token budget and API Cost Calculation
 
system_tokens = int(input("\nEnter system prompt tokens: "))
query_tokens = int(input("Enter user query tokens: "))
number_of_chunks = int(input("Enter number of retrieved chunks: "))
tokens_per_chunk = int(input("Enter average tokens per chunk: "))
retrieved_tokens = number_of_chunks * tokens_per_chunk
history_tokens = int(input("Enter previous chat history tokens: "))
output_tokens = int(input("Enter expected output tokens per request: "))
requests_per_day = int(input("Enter number of requests per day: "))
 
input_tokens = (system_tokens+ query_tokens+ retrieved_tokens+ history_tokens)
 
total_tokens_per_request = input_tokens + output_tokens
 
daily_input_tokens = input_tokens * requests_per_day
 
daily_output_tokens = output_tokens * requests_per_day
 
daily_total_tokens = daily_input_tokens + daily_output_tokens
 
monthly_total_tokens = daily_total_tokens * 30
 
input_price = float(input("\nEnter input price per million tokens: "))
 
output_price = float(input("Enter output price per million tokens: "))
 
input_cost = (input_tokens / 1000000) * input_price
 
output_cost = (output_tokens / 1000000) * output_price
 
cost_per_request = input_cost + output_cost
 
daily_cost = cost_per_request * requests_per_day
 
monthly_cost = daily_cost * 30
 
yearly_cost = monthly_cost * 12
 
print("\n----- TOKEN CONSUMPTION PER REQUEST -----")
print("System Prompt Tokens:", system_tokens)
print("User Query Tokens:", query_tokens)
print("Retrieved Chunk Tokens:", retrieved_tokens)
print("Previous Chat History Tokens:", history_tokens)
print("Total Input Tokens:", input_tokens)
print("Expected Output Tokens:", output_tokens)
print("Total Tokens Per Request:", total_tokens_per_request)
 
print("\n----- DAILY TOKEN CONSUMPTION -----")
print("Daily Input Tokens:", daily_input_tokens)
print("Daily Output Tokens:", daily_output_tokens)
print("Daily Total Tokens:", daily_total_tokens)
 
print("\nMonthly Total Tokens:", monthly_total_tokens)
 
print("\n----- API COST ESTIMATION -----")
print("Cost Per Request:", cost_per_request)
print("Daily API Cost:", daily_cost)
print("Monthly API Cost:", monthly_cost)
print("Yearly API Cost:", yearly_cost)