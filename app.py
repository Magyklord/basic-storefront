#these lines actually fetch the flask API and json thing
from flask import Flask, jsonify, request,render_template
import sqlite3
#app is the file name and the line below basically lets us create a new flask application
app = Flask(__name__)

#first function to show all the products
@app.route("/products") # so all the request start with an @app.route and so on
def get_products():
    #two basic connectivity lines as usual
    conn = sqlite3.connect("store.db")
    cur = conn.cursor()
    #execute again since we're getting a query done
    cur.execute("SELECT * FROM products")
    rows = cur.fetchall() #we define a variable rows here to get all the stuff and then put it in a print command or we could just skip the rows part and directly write fetchall
    
    #there isnt another commit line here since we dont wanna end the file yet?
    conn.close()

    return jsonify(rows) 


@app.route("/buy", methods=["POST"]) #post lets us get something back
def buy_product():

    data = request.json #initalize the request?
    product_id = data["product_id"] 
    user_id = data["user_id"]
    quantity = data["quantity"]
    #connectivity lines below
    conn = sqlite3.connect("store.db")
    cur = conn.cursor()

    #checking current stock
    #the comma makes product_id become a tuple 
    cur.execute("SELECT stock FROM products WHERE id=?",(product_id,))
    stock = cur.fetchone()[0]

    if stock < quantity:
        conn.close()
        return jsonify({"error":"not enough stock"})

    #updating stock below
    
    #this is the actual stock updation code going on , "?" once again means something thats referenced later
    cur.execute(
        "UPDATE products SET stock = stock - ? WHERE id = ?",
        (quantity, product_id)
    )

    cur.execute(
        "INSERT INTO sales (user_id, product_id, quantity, date) VALUES (?, ?, ?, datetime('now'))", #datetime now is a function to get the immediate time and date
        (user_id, product_id, quantity)
    )

    conn.commit()
    conn.close()

    return jsonify({"message": "Purchase successful"})


@app.route("/sales") #gets the sales record after any purchases
def get_sales():

    conn = sqlite3.connect("store.db")
    cur = conn.cursor()

    cur.execute("SELECT * FROM sales")
    rows = cur.fetchall()

    conn.close()
    #sales request doesnt have conn.commit() since its just giving us the data , not actually tampering or modiying

    return jsonify(rows)
#html connection
@app.route("/")
def home():
    return render_template("index.html")

@app.route("/add-product",methods=["POST"]) #adding products
def add_product():
    data = request.json #initalize the request
    name = data["name"]
    price = data["price"]
    stock = data["stock"]
    description = data["description"]

    conn = sqlite3.connect("store.db")
    cur = conn.cursor()

    cur.execute("INSERT INTO products(name,price,stock,description)VALUES(?,?,?,?)",(name,price,stock,description)) #insert queries
    conn.commit()
    conn.close()

    return jsonify({"message":"Product added"})

@app.route("/delete-product/<int:product_id>",methods=["DELETE"]) #deletion of a record

def delete_product(product_id):
    conn =sqlite3.connect("store.db")
    cur = conn.cursor()
    #the comma makes product id a tuple - why? - so when executing , uyou can expect multiple values later
    cur.execute("DELETE FROM products WHERE id = ?",(product_id,))

    conn.commit()
    conn.close()

    return jsonify({"message":"Product deleted"})

@app.route("/admin") #connection to the admin page 
def admin():
    return render_template("admin.html")


if __name__ == "__main__": #ending lines just remember
    app.run(debug=True)
