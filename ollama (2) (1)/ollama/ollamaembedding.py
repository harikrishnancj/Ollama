import ollama

text='what is that'

r=ollama.embeddings(model='nomic-embed-text:v1.5',prompt=text)

print(r)

