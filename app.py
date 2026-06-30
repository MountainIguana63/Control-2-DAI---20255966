from flask import Flask, jsonify, request
app = Flask(__name__)


# Repositorio temporal de datos, Esto no representa persistencia de datos
# Le pediremos que, como servidor, que una vez se empeice a ejecutar, se mantenga como servidor
libros = {
    101:{
        "id": 101, "titulo": "Clean Code", "autor": "Robert C. Martin", "disponible":True},
    102:{
        "id": 102, "titulo": "Python Crash C", "autor": "Eric Matthes", "disponible":True},
    103:{
        "id": 103, "titulo": "Architecture Patterns", "autor": "GoF", "disponible":True},
    } # Fuente de datos con la que trabajaré cada que inicie el proyecto

@app.get("/") # cuando la app reciba un get con su url por defecto (127.0.0.1:5000), osea esta función se ejecutará cuando reciba esa "url"
def inicio():
    return jsonify(
        {
            "mensaje": "API EST de Biblioteca Universitaria",
            "version": "1.0",
            "endpoints": [
                "GET /libros", # Muestra todos los libros
                "GET /libros/<id>", # Información de UN libro
                "POST /libros", # Crear un nuevi libro
                "PUT /libros/<id>", # Modificar la disponibilidad
                "DELETE /libros/<id>" # Borrar un libro
            ]
        }
    )

if __name__ == "__main__":
    app.run(debug=True)
    
# En la terminal CTRL + C = detener
