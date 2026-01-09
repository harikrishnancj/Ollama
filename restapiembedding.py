import requests
import json

url='http://localhost:11434/api/embed'


payload={
    'model':'nomic-embed-text:v1.5',
    'prompt':'what is that'
}

r=requests.post(url=url,json=payload)

print(r)