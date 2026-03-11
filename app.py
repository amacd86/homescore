from flask import Flask, render_template, request, redirect, url_for
from database import init_db, get_all_properties, add_property, get_property, delete_property, update_property

app = Flask(__name__)

@app.route('/')
def index():
    properties = get_all_properties()
    return render_template('index.html', properties=properties)

@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        add_property(request.form)
        return redirect(url_for('index'))
    return render_template('add.html')

@app.route('/property/<int:id>')
def detail(id):
    prop = get_property(id)
    if not prop:
        return redirect(url_for('index'))
    return render_template('detail.html', prop=prop)

@app.route('/property/<int:id>/edit', methods=['GET', 'POST'])
def edit(id):
    prop = get_property(id)
    if not prop:
        return redirect(url_for('index'))
    if request.method == 'POST':
        update_property(id, request.form)
        return redirect(url_for('detail', id=id))
    return render_template('add.html', prop=prop, editing=True)

@app.route('/property/<int:id>/delete', methods=['POST'])
def delete(id):
    delete_property(id)
    return redirect(url_for('index'))

if __name__ == '__main__':
    init_db()
    app.run(host='0.0.0.0', port=5086, debug=True)