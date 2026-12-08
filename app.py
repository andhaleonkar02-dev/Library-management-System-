from flask import Flask, render_template, request, redirect, flash
from pymongo import MongoClient
from bson.objectid import ObjectId

app = Flask(__name__)
app.secret_key = "library123"


client = MongoClient("mongodb://localhost:27017/")
db = client["LibraryDB"]
books = db["books"]


@app.route("/")
def home():
    total_books = books.count_documents({})
    return render_template("index.html",total_books=total_books)


@app.route("/add", methods=["GET", "POST"])
def add_book():
    if request.method == "POST":
        book = {
            "book_name": request.form["book_name"],
            "author": request.form["author"],
            "price": request.form["price"]
        }

        books.insert_one(book)
        flash("Book added successfully!","success")

        return redirect("/")

    return render_template("add_book.html")


@app.route("/books")
def view_books():
    search = request.args.get("search")

    if search:
        all_books = books.find({
            "book_name": {"$regex": search, "$options": "i"}
        })
    else:
        all_books = books.find()

    return render_template(
        "view_books.html",
        books=all_books,
        search=search
    )

@app.route("/edit/<id>", methods=["GET", "POST"])
def edit_book(id):

    if request.method == "POST":

        books.update_one(
            {"_id": ObjectId(id)},
            {
                "$set": {
                    "book_name": request.form["book_name"],
                    "author": request.form["author"],
                    "price": request.form["price"]
                }
            }
        )
        flash("Book updated successfully!","success")
        return redirect("/books")

    book = books.find_one({"_id": ObjectId(id)})

    return render_template("edit_book.html", book=book)
@app.route("/delete/<id>")
def delete_book(id):

    books.delete_one({"_id":ObjectId(id)})
    flash("Book deleted successfully!","danger")
    return redirect("/books")        


if __name__ == "__main__":
    app.run(debug=True)

