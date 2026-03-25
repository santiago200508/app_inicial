from flask import jsonify, request
from conexion.config import app, db
from funciones.metodos import cargar, mostrar, mostarxId, guardar, actProducto, borrarAlumno
from modelos.productoModelo import Producto

@app.route("/")
def index():
    return cargar()

@app.route("/api/producto", methods=["GET"])
def cargar_All():
    return mostrar()

@app.route("/api/producto/<int:id>", methods=["GET"])
def mostar_Id(id):
    return mostarxId(id)

@app.route("/api/add", methods=["POST"])
def guardarProducto():
    return guardar(db)

@app.route("/api/update/<int:id>", methods=["PUT"])
def act_Producto(id):
    return actProducto(id, db)

@app.route("/api/borrar/<int:id>", methods=["DELETE"])
def borrar_Producto(id):
    return borrarAlumno(id, db)

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)