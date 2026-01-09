import ollama

p="what is AI"
r=ollama.generate(model='llama3',prompt=p)
#print(r)
#print(r.response)
print(r.model_dump().keys())