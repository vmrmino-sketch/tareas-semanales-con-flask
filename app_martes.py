from flask import Flask, jsonify
import psycopg2

app = Flask(__name__)

def obtener_conexion():
    return psycopg2.connect(
        host="localhost",
        port=5433,
        database="tareas_semana", 
        user="postgres",
        password="12345"
    )

@app.route("/martes")
def inicio():
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    cursor.execute("SELECT * FROM actividades_martes")
    registros = cursor.fetchall()
    cursor.close()
    conexion.close()

    lista = []
    for reg in registros:
        lista.append({
            "id": reg[0],
            "mensaje": reg[1],
            "actividad": reg[2]
        })    
    return jsonify(lista)

if __name__ == "__main__":
    app.run(debug=True)