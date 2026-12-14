import csv
import os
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
        title = record.get("title")
        if not title:
            continue
        authors = record.get("author_name") or []
        try:
            year = int(str(record.get("first_publish_year")))
        except ValueError:
            year = "Unknown"
        book = {
            "title": title,
            "author": ", ".join(authors) or "Unknown author",
            "year": year,
        }
        books.append(book)

    return books


def display_results(results):
    """Print the matching books in a readable format."""
    if not results:
        print("No books found.")
        return

    print(f"\nShowing {len(results)} result(s):")
    for number, book in enumerate(results, start=1):
        print(f"{number}. {book['title']}")
        print(f"   Author: {book['author']} | First published: {book['year']}")

def export_to_csv(books, filename):
    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=["title", "author", "year"])
        writer.writeheader()
        writer.writerows(books)

def main():
    title = input("Enter a book title: ").strip()
    if not title:
        print("Please enter a book title.")
        return

    data = fetch_data(title)
    if not data:
        return

    books = process_data(data)
    display_results(books)
    if books:
        export_to_csv(books, "books.csv")
        print("CSV saved to:", os.path.abspath("books.csv"))

if __name__ == "__main__":
    main()
