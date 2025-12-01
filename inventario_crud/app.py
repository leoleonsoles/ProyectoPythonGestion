from flask import Flask, render_template, request, redirect
from models import Producto, Inventario
from utils import filtrar_por_precio, nombres_productos

app = Flask(__name__)
inventario = Inventario()

@app.route("/")
def index():
    return render_template("index.html", inventario=inventario.listar())

@app.route("/agregar", methods=["POST"])
def agregar():
    producto = Producto(
        request.form["nombre"],
        request.form["cantidad"],
        request.form["precio"]
    )
    inventario.agregar(producto)
    return redirect("/")

@app.route("/eliminar/<int:index>")
def eliminar(index):
    inventario.eliminar(index)
    return redirect("/")

@app.route("/filtrar")
def filtrar():
    baratos = filtrar_por_precio(inventario.listar(), 50)
    return render_template("index.html", inventario=baratos)

if __name__ == "__main__":
    app.run(debug=True)
