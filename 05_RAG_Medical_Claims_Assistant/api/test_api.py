import requests

url = "http://127.0.0.1:8000/ask"

response = requests.post(
    url,
    params={
        "question":"What is Artificial Intelligence?"
    }
)

print(response.json())