from flask import Flask, render_template, request, redirect, url_for
import os
import sqlite3

app = Flask(__name__)
DATABASE = os.path.join(app.root_path, "bookstore.db")


def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


@app.route("/", methods=["GET"])
def home():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM category ORDER BY categoryId")
    categories = cursor.fetchall()
    conn.close()
    return render_template("index.html", categories=categories)


@app.route("/category", methods=["GET"])
def category():
    category_id = request.args.get("categoryId", type=int)
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM category ORDER BY categoryId")
    categories = cursor.fetchall()

    cursor.execute("SELECT * FROM category WHERE categoryId = ?", (category_id,))
    selected_category = cursor.fetchone()
    if selected_category is None:
        conn.close()
        return render_template("error.html", categories=categories,
                               error="Category not found."), 404

    cursor.execute("""
        SELECT * FROM book
        WHERE categoryId = ?
        ORDER BY title
    """, (category_id,))
    books = cursor.fetchall()
    conn.close()
    return render_template("category.html", categories=categories,
                           selectedCategory=selected_category, books=books,
                           pageTitle=selected_category["categoryName"],
                           searchTerm=None, readNowPage=False)


@app.route("/search", methods=["POST"])
def search():
    term = request.form.get("search", "").strip()
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM category ORDER BY categoryId")
    categories = cursor.fetchall()
    cursor.execute("""
        SELECT * FROM book
        WHERE title LIKE ?
        ORDER BY title
    """, ("%" + term + "%",))
    books = cursor.fetchall()
    conn.close()
    return render_template("category.html", categories=categories,
                           selectedCategory=None, books=books,
                           pageTitle="Search results", searchTerm=term,
                           readNowPage=False)


@app.route("/book", methods=["GET"])
def book_detail():
    book_id = request.args.get("bookId", type=int)
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM category ORDER BY categoryId")
    categories = cursor.fetchall()
    cursor.execute("""
        SELECT book.*, category.categoryName
        FROM book
        JOIN category ON book.categoryId = category.categoryId
        WHERE book.bookId = ?
    """, (book_id,))
    book = cursor.fetchone()
    conn.close()
    if book is None:
        return render_template("error.html", categories=categories,
                               error="Book not found."), 404
    return render_template("book_detail.html", categories=categories, book=book)


# Additional feature: show books whose readNow value is 1.
@app.route("/read-now", methods=["GET"])
def read_now():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM category ORDER BY categoryId")
    categories = cursor.fetchall()
    cursor.execute("""
        SELECT * FROM book
        WHERE readNow = 1
        ORDER BY title
    """)
    books = cursor.fetchall()
    conn.close()
    return render_template("category.html", categories=categories,
                           selectedCategory=None, books=books,
                           pageTitle="Read Now", searchTerm=None,
                           readNowPage=True)


# Add Book was already present in the teacher's example.
@app.route("/add-book", methods=["GET", "POST"])
def add_book():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM category ORDER BY categoryId")
    categories = cursor.fetchall()
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        author = request.form.get("author", "").strip()
        isbn = request.form.get("isbn", "").strip()
        price = request.form.get("price", type=float)
        image = request.form.get("image", "").strip()
        category_id = request.form.get("categoryId", type=int)
        read_now_value = 1 if request.form.get("readNow") == "1" else 0
        if not title or not author or not isbn or price is None or price < 0:
            conn.close()
            return render_template("add_book.html", categories=categories,
                                   error="Enter a title, author, ISBN and valid price."), 400
        # Keep the image local; use a catalog placeholder if no file exists.
        if not image or os.path.basename(image) != image or not os.path.isfile(
                os.path.join(app.root_path, "static", "images", "books", image)):
            image = "placeholder.jpg"
        try:
            cursor.execute("""
                INSERT INTO book (categoryId, title, author, isbn, price, image, readNow)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (category_id, title, author, isbn, price, image, read_now_value))
            conn.commit()
            book_id = cursor.lastrowid
        except sqlite3.IntegrityError:
            conn.rollback()
            conn.close()
            return render_template("add_book.html", categories=categories,
                                   error="Check the category and use a unique ISBN."), 400
        conn.close()
        return redirect(url_for("book_detail", bookId=book_id))
    conn.close()
    return render_template("add_book.html", categories=categories, error=None)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port)
