# Open Library Book Search

A Python command-line tool that searches for books by title using the
[Open Library Search API](https://openlibrary.org/dev/docs/api/search).
It shows up to 10 results with the title, author, and first publication year.

## Install

From the project folder, run these commands on macOS or Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Run

```bash
python main.py
```

At the `Enter a book title:` prompt, type a full title or part of a title,
such as `Harry Potter`, and press Enter. The program prints a numbered
list of matching books. It displays a message if the title is empty,
no books match, or the API request fails.

## Data Cleaning Decisions

I chose Option B. My program saves the book title, author, and year
in `books.csv`.

- **Title:** If a book has no title, I skip it.
- **Author:** If a book has more than one author, I put all the names
  in one column. If there is no author, I write `Unknown author`.
- **Year:** I use `int()` to turn the year into a whole number.
  If the year is missing or `int()` gives an error, I write `Unknown`.

## Video Demo

[Watch my final project demo on Loom](https://www.loom.com/share/3ebaaa2db5034ec99170fd65832dc45b)
