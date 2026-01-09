import requests
import json

url='http://localhost:11434/api/generate'

payload={
    'model':'llama3',
    'prompt':'what is ai'

}

r=requests.post(url=url,json=payload,stream=True)

#for i in r.iter_lines(): run this in orer identify why we use second loop get ouput as we want
#   print(i)


output=''

for i in r.iter_lines():
    if i:
        data=json.loads(i.decode('utf-8'))
        if "response" in data:
            output+=data['response']
        if data.get("done"):
            break

print(output)