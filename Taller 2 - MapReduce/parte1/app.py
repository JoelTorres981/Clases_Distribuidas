from flask import Flask, render_template, request, redirect
import sqlite3
import os

app = Flask(__name__)
DB_PATH = "datos.db"

def init_db():
    """Crea la base de datos y la tabla si no existen."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS reportes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            usuario TEXT NOT NULL,
            equipo TEXT NOT NULL,
            descripcion TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

@app.route('/')
def home():
    return render_template('formulario.html')

@app.route('/enviar', methods=['POST'])
def enviar():
    usuario = request.form.get('usuario')
    equipo = request.form.get('equipo')
    descripcion = request.form.get('descripcion')
    
    if usuario and equipo and descripcion:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO reportes (usuario, equipo, descripcion) VALUES (?, ?, ?)",
            (usuario, equipo, descripcion)
        )
        conn.commit()
        conn.close()
        
    return redirect('/')

if __name__ == '__main__':
    init_db()
    # Ejecutamos en modo producción/hilos activados para soportar las pruebas de carga
    app.run(debug=False, host='0.0.0.0', port=5000, threaded=True)