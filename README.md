# Smart Library Management System — Python Project 2

A command-line library catalogue built with Python's Unit 2 data structures: strings, lists, tuples, sets and dictionaries.

## Features
- Add books with duplicate-ID checks and ISBN validation
- Display and search books by title
- Update book details and remove records
- Mark books as borrowed or returned
- Search by author
- Reports: unique categories/authors, available-book count, and alphabetical listing
- Saves records in `library_data.json` so the catalogue remains between runs

## Requirements
- Python 3.8 or newer
- No third-party packages

## Run
1. Download or clone this repository.
2. Open a terminal in this folder.
3. Run:
   ```bash
   python main.py
   ```

## Data structures used
- **String:** book names, author, category and messages
- **List:** catalogue of book records
- **Dictionary:** fields belonging to each book
- **Tuple:** ISBN stored as a tuple of two parts
- **Set:** unique categories and authors in reports

## Project layout
```text
Project_2_Smart_Library/
├── main.py
├── README.md
└── library_data.json   # created automatically after saving records
```
