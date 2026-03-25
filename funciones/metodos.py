from flask import jsonify, request
from modelos.productoModelo import Producto, db

def cargar():
    dato = {"mensaje": "Esta es una prueba...."}
    return jsonify(dato)

def mostrar():
    productos = Producto.query.all()
    return jsonify([producto.to_Dic() for producto in productos])

def mostarxId(id):
    producto = Producto.query.get(id)
    if producto:
        return jsonify([producto.to_Dic()])
    return jsonify({"Mensaje": "El Producto no existe...."}), 404

def guardar(db):
    nuevoProducto = request.get_json()
    if not nuevoProducto or "nom_prod" not in nuevoProducto:
        return jsonify({"Mensaje": "El Producto / Nombre Producto es obligatorio...."}), 400
    producto = Producto(
        id_prod=nuevoProducto['id_prod'],
        nombre=nuevoProducto['nom_prod'],
        proveedor=nuevoProducto['proveedor']
    )
    db.session.add(producto)
    db.session.commit()
    return jsonify({"Mensaje": "El Producto ha sido creado...."}), 201

def actProducto(id, db):
    producto = Producto.query.get(id)
    nuevoProducto = request.get_json()
    if producto:
        producto.nombre = nuevoProducto['nom_prod']
        producto.proveedor = nuevoProducto['proveedor']
        db.session.commit()
        return jsonify({"Mensaje": "El Producto ha sido actualizado...."}), 201
    else:
        return jsonify({"Mensaje": "El Producto NO se encuentra...."}), 404

def borrarAlumno(id, db):
    producto = Producto.query.get(id)
    if producto:
        db.session.delete(producto)
        db.session.commit()
        return jsonify({"Mensaje": "El Producto ha sido eliminado...."}), 201
    else:
        return jsonify({"Mensaje": "El Producto NO se encuentra...."}), 404