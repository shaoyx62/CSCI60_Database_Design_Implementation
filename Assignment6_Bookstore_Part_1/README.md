**Name:** Yixuan Shao

## Description

This project is a bookstore application built with SQLite3 and Python. It stores books in four categories: Classics, Science Fiction, Nonfiction, and Design and Technology. Each book has a title, author, ISBN, price, image filename, and a `readNow` flag (0 or 1). The image names are stored as text.
The `category` table has a one-to-many relationship with the `book` table. Each book belongs to one category, and each category can contain multiple books. `book.categoryId` is a foreign key referencing `category.categoryId`.

## Files

- `create.sql` - creates the tables
- `insert.sql` - inserts sample categories and books
- `bookstore_cli.py` - Python CRUD program
- `bookstore.db` - database file you will create by running the commands below

## Create the database

Run these commands in the terminal:

```bash
python3 - <<'PY'
import sqlite3
sqlite3.connect('bookstore.db').close()
PY
```

Then load the SQL files using SQLite in Python or DB Browser for SQLite.

If your environment has the `sqlite3` shell installed, you can run:

```bash
sqlite3 bookstore.db < createTables.sql
sqlite3 bookstore.db < insertRows.sql
```

## Run the Python CLI

From the same folder, run:

```bash
python3 bookstore_cli.py
```

## Notes

- This example uses parameterized queries in Python.
- The `image` field stores the filename only.
- The actual images can be reused later in the Flask web app.


