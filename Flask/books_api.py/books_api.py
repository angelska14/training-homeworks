from flask import Flask, jsonify, request

app = Flask(__name__)

# ---------------------------------
#   In-memory data storage
# ---------------------------------
# Dictionary acting as a "database"
# Key = ID (int)
# Value = dictionary with book information
books = {
    1: {"title": "Sample Book 1", "author": "Author 1"},
    2: {"title": "Sample Book 2", "author": "Author 2"},
}


# ---------------------------------
#   Helper function for ID
# ---------------------------------
def next_id():
  if not books:
      return 1
  return max(books.keys()) + 1


# ---------------------------------
#            ROUTES
# ---------------------------------
@app.route("/")
def home():
    return "Books API — Homework #1"


# ---------------- GET /books ----------------
@app.route("/books", methods=["GET"])
def get_books():
   return jsonify(list(books.values()))


# ---------------- GET /books/<id> ----------------
@app.route("/books/<int:book_id>", methods=["GET"])
def get_book(book_id):
 if book_id in books:
     return jsonify(books[book_id])
 return jsonify({"message": "Book not found"}), 404


# ---------------- POST /books ----------------
@app.route("/books", methods=["POST"])
def add_book():
    data = request.json

    title = data.get("title")
    author = data.get("author")

    if not title or not author:
     return jsonify({"message": "Neither title or author is found"}), 4040

    new_id = next_id()

    books[new_id] = {"title": title, "author": author}

    return jsonify({"id": new_id, **books[new_id]}), 201



# ---------------- PUT /books/<id> ----------------
@app.route("/books/<int:book_id>", methods=["PUT"])
def update_book(book_id):
    if book_id not in books:
        return jsonify({"message": "Book not found"}), 404

    data = request.json

    if "title" in data:
        books[book_id]["title"] = data["title"]

    if "author" in data:
        books[book_id]["author"] = data["author"]

    return jsonify({"id": book_id, **books[book_id]})



# ---------------- DELETE /books/<id> ----------------
@app.route("/books/<int:book_id>", methods=["DELETE"])
def delete_book(book_id):
    if book_id not in books:
        return jsonify({"message": "Book not found"}), 404

    del books[book_id]
    return jsonify({"message": "Deleted book"})


# ---------------------------------
#   Run the application
# ---------------------------------
if __name__ == "__main__":
    app.run(debug=True)
