import requests

r = requests.post(
    "http://localhost:11434/api/embed",
    json={
        "model": "bge-m3",
        "input": "hello"
    }
)

print(r.status_code)
print(r.text)