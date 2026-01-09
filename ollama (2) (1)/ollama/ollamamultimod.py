import ollama
import base64 #with base encode

image_path = r"C:\Users\anila\Downloads\WhatsApp Image 2026-01-01 at 3.31.53 PM.jpeg"

with open(image_path,'rb') as f:
    s=f.read()

image=base64.b64encode(s).decode('utf-8')

p='analyse the page read all text andgive it all back you are document reader '
r=ollama.generate(model='qwen3-vl:2b',prompt=p,images=[image])
print(r['response'])