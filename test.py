import ollama

# Simple function to summarize prediction results
def generate_summary(predicted, actual):
    prompt = f"The predicted flight price was ₹{predicted}, but the actual price was ₹{actual}. Summarize this in one line."
    response = ollama.chat(model='llama2', messages=[{"role": "user", "content": prompt}])
    return response['message']['content']

# Example test
summary = generate_summary(10450, 15000)
print("Summary:", summary)
