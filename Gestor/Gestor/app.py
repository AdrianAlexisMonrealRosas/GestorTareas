from flask import Flask, render_template, redirect, url_for, request, flash, session
from pymongo import MongoClient

app = Flask(__name__)
app.secret_key = 'secreto'

@app.route('/')
def registro():
    return render_template('registro.html', active_page='registro')

@app.route('/registrar', methods=['POST'])
def registrar():
    flash("Usuario registrado correctamente")
    return redirect(url_for('inicio'))

@app.route('/inicio')
def inicio():
    return render_template('inicio.html', active_page='inicio')

@app.route('/login', methods=['POST'])
def login():
    email = request.form['email']
    password = request.form['password']
    return redirect(url_for('tareas'))

@app.route('/tareas')
def tareas():

    return render_template('tareas.html', active_page='tareas')

@app.route('/logout')
def logout():
    session.pop('usuario', None)
    flash("Sesión cerrada")
    return redirect(url_for('registro'))

@app.route('/recuperar')
def recuperar():
    return render_template('recuperar.html', active_page='recuperar')

if __name__ == '__main__':
    app.run(debug=True)