import ollama

prompt = """
List the top cricket players of all time.
"""

r = ollama.generate(
    model="llama3",
    prompt=prompt,
    options={
        "temperature": 0.5,
        "top_k": 40,
        "top_p": 0.9,
        "num_predict": 400
    }
)

print(r["response"])
