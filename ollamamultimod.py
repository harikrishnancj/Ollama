import ollama
import base64 #with base encode

image_path = r"C:\Users\anila\OneDrive\Documents\ollama\sunflower.jpeg"

with open(image_path,'rb') as f:
    s=f.read()

image=base64.b64encode(s).decode('utf-8')

p='explain image '
r=ollama.generate(model='qwen3-vl:2b',prompt=p,images=[image])
print(r['response'])