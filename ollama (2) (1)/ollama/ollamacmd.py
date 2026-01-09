import ollama

local_mod=ollama.list()

print(local_mod)

#pull model

'p=ollam.pull(model_name,stream=true)'

'ollama.delete("model_name")'