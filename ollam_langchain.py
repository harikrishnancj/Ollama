from langchain_community.llms import Ollama
from langchain_community.embeddings import OllamaEmbeddings

model=OllamaEmbeddings(model='nomic-embed-text:v1.5')

query='whats is that'

emb=model.embed_query(query)

print(emb)