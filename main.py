import requests

API_URL = "https://openlibrary.org/search.json"  # Replace with your chosen API endpoint


def fetch_data(title):
    """Fetch data from the API. Returns the raw JSON response, or an empty list on failure."""
    try:
        params = {
         "title": title,
         "fields": "title,author_name,first_publish_year",
         "limit": 10,
     }
        response = requests.get(API_URL, params=params, timeout=15)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error: could not fetch data. {e}")
        return []


def process_data(data):
    """Convert Open Library records into a list of book dictionaries."""
    books = []

    for record in data.get("docs", []):
        authors = record.get("author_name") or []
        book = {
            "title": record.get("title") or "Unknown title",
            "author": ", ".join(authors) or "Unknown author",
            "year": record.get("first_publish_year") or "Unknown",
        }
        books.append(book)

    return books


def display_results(results):
    """Print results to the terminal in a readable format."""
    pass


def main():
    data = fetch_data("Harry Potter")
    if data:
        books = process_data(data)
        print(books[:1])


if __name__ == "__main__":
    main()
