import requests

url = "https://jsonplaceholder.typicode.com/posts"

response = requests.get(url)
data = response.json()

print("\n=== API DATA FETCHED SUCCESSFULLY ===\n")

search = input("Enter keyword to search in title: ")

filtered = []

for item in data:
    if search.lower() in item["title"].lower():
        filtered.append(item)

print("\n=== SEARCH RESULTS ===\n")

if filtered:
    for item in filtered[:10]:
        print("ID:", item["id"])
        print("Title:", item["title"])
        print("-" * 40)
else:
    print("No results found")