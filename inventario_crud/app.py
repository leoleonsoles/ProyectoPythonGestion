from flask import Flask, render_template, request, redirect
from utils import obtener_todos, agregar_producto, obtener_por_id, editar_producto, eliminar_producto, vender_producto

app = Flask(__name__)

@app.route("/")
def index():
    productos = obtener_todos()
    return render_template("index.html", productos=productos)

@app.route("/agregar", methods=["POST"])
def agregar():
    agregar_producto(request.form["nombre"], request.form["cantidad"], request.form["precio"])
    return redirect("/")

@app.route("/editar/<int:id>", methods=["POST"])
def editar(id):
    editar_producto(id, request.form["nombre"], request.form["cantidad"], request.form["precio"])
    return redirect("/")

@app.route("/vender/<int:id>", methods=["POST"])
def vender(id):
    cantidad = int(request.form["cantidad_vendida"])
    vender_producto(id, cantidad)
    return redirect("/")

@app.route("/eliminar/<int:id>")
def eliminar(id):
    eliminar_producto(id)
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)
