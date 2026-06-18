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


@app.route("/")
@app.route("/jueves")
def inicio():
    conexion = None
    cursor = None
    try:
        conexion = obtener_conexion()
        cursor = conexion.cursor()
        
        cursor.execute("SELECT * FROM actividades_jueves")
        registros = cursor.fetchall()
        
        lista = []
        for reg in registros:
            lista.append({
                "id": reg[0],
                "actividad": reg[1],
                "observacion": reg[2]
            })    
        return jsonify(lista)
    except Exception as e:
        return jsonify({"error": str(e)})
    finally:
        if cursor:
            cursor.close()
        if conexion:
            conexion.close()

if __name__ == "__main__":
    app.run(debug=True)