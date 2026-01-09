import ollama
#without base encode



image_path = [r"C:\Users\anila\OneDrive\Documents\ollama\sunflower.jpeg",r"C:\Users\anila\OneDrive\Documents\ollama\rose.jpeg",r"C:\Users\anila\OneDrive\Documents\ollama\lilly.webp"]


p='explain image '
r=ollama.generate(model='qwen3-vl:2b',prompt=p,images=image_path)
print(r['response'])