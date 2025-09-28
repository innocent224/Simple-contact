from flask import Flask, render_template, request, redirect
from contact_book import ContactBook
from storage import Storage

app = Flask(__name__)
contact_book = ContactBook(Storage())

@app.route('/')
def index():
    contacts = contact_book.get_contacts()
    return render_template('index.html', contacts=contacts)

@app.route('/edit/<int:index>', methods=['POST'])
def edit_contact(index):
    name = request.form['name']
    phone = request.form['phone']
    contact_book.edit_contact(index, name, phone)
    return redirect('/')

@app.route('/delete/<int:index>', methods=['POST'])
def delete_contact(index):
    contact_book.delete_contact(index)
    return redirect('/')

@app.route('/add', methods=['POST'])
def add_contact():
    name = request.form['name']
    phone = request.form['phone']
    contact_book.add_contact(name, phone)
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)