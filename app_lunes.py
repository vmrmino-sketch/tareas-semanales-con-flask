from flask import Flask, jsonify
import psycopg2

app = Flask(__name__)

# Método para conectar a la base de datos
def obtener_conexion():
    return psycopg2.connect(
        host="localhost",
        port=5433,
        database="tareas_semana", 
        user="postgres",
        password="12345"
    )

# --- RUTA PRINCIPAL (Para evitar el Not Found) ---
@app.route("/")
def inicio():
    return "<h1>¡El servidor funciona!</h1> <p>Para ver las actividades agrega <b>/lunes</b> al final de la dirección web de arriba.</p>"

# --- RUTA DEL LUNES ---
@app.route("/lunes")
def ruta_lunes():
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    cursor.execute("SELECT * FROM actividades_lunes")
    registros = cursor.fetchall()
    cursor.close()
    conexion.close()

    lista = []
    for reg in registros:
        lista.append({"id": reg[0], "mensaje": reg[1], "actividad": reg[2]})    
    return jsonify(lista)

if __name__ == "__main__":
    app.run(debug=True)