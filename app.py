from flask import Flask,request,render_template,jsonify, session, redirect,url_for
import json

app = Flask(__name__)
app.secret_key = "supersecretkey" # needed for cart later

def load_products():
    with open('products.json','r',encoding='utf-8') as f:
        return json.load(f)

@app.route('/')
def home():
    products = load_products()
    return render_template('index.html', products=products)

@app.route('/product/<int:product_id>')
def product_detail(product_id):
    products = load_products()
    product = next((p for p in products if p['id']== product_id),None) # the next() function is the short and clean version to loop through the whole list and stop when matching 
    if product is None:
        return 'Prodcut not found',404
    return render_template('product.html',product=product)

@app.route('/cart')

def view_cart():
    cart = session.get('cart',{})
    products = load_products()
    cart_items = []
    total = 0
    for pid,quantity in cart.items(): # loop through dict
        #find the product with this id
        product = next((p for p in products if str(p['id']) == pid),None)
        if product:
            product_copy = product.copy() # don't modify original
            product_copy['quantity'] = quantity
            product_copy['subtotal'] = product_copy['price'] * quantity
            cart_items.append(product_copy)
            total += product_copy['subtotal']
    # get total items for the header button
    total_items = sum(cart.values())
    return render_template('cart.html', cart_items=cart_items, total=total,total_items=total_items)

@app.route('/add_to_cart/<int:product_id>')
def add_to_cart(product_id):
    #get the cart dict from session, or create empty list if none
    cart = session.get('cart',{})

    #if product already in cart, add 1 else set to 1
    if str(product_id) in cart:
        cart[str(product_id)]+= 1
    else:
        cart[str(product_id)] = 1
    session['cart'] = cart    
    session.modified = True # Tell Flask the session changed
    return redirect(url_for('home')) # Send user back to homepage
@app.route('/remove_from_cart/<int:product_id>')
def remove_from_cart(product_id):
    pass

if __name__ == '__main__':
    app.run(debug=True)