import ollama

p='what is core idea of AI'
r=ollama.generate(model='llama3',prompt=p,stream=True)

for i in r:
    print(i['response'],end='')