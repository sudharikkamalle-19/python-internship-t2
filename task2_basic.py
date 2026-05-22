import requests

url = "https://jsonplaceholder.typicode.com/posts"

response = requests.get(url)
data = response.json()

print("First 5 API Results:\n")

for item in data[:5]:
    print("ID:", item["id"])
    print("Title:", item["title"])
    print("-" * 40)