import requests

url = "https://jsonplaceholder.typicode.com/posts"

def fetch_data():
    try:
        response = requests.get(url)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print("Error fetching API:", e)
        return []

def show_all(data):
    print("\n=== ALL POSTS ===\n")
    for item in data[:10]:
        print(f"ID: {item['id']}")
        print(f"Title: {item['title']}")
        print("-" * 50)

def search_data(data):
    print("\nSearch Options:")
    print("1. Search by Title")
    print("2. Search by ID")

    choice = input("Enter choice: ")

    if choice == "1":
        keyword = input("Enter keyword: ")
        results = [item for item in data if keyword.lower() in item["title"].lower()]

    elif choice == "2":
        try:
            id_search = int(input("Enter ID: "))
            results = [item for item in data if item["id"] == id_search]
        except:
            print("Invalid ID format")
            return
    else:
        print("Invalid choice")
        return

    print("\n=== SEARCH RESULTS ===\n")

    if results:
        for item in results:
            print(f"ID: {item['id']}")
            print(f"Title: {item['title']}")
            print("-" * 50)
    else:
        print("No results found")

def main():
    data = fetch_data()

    if not data:
        return

    while True:
        print("\n===== PYTHON API PROJECT =====")
        print("1. Show All Posts")
        print("2. Search Posts")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            show_all(data)

        elif choice == "2":
            search_data(data)

        elif choice == "3":
            print("Exiting program... Goodbye!")
            break

        else:
            print("Invalid choice, try again")

if __name__ == "__main__":
    main()