from flask import Flask, render_template, request, redirect, url_for, flash
from sqlalchemy import func
from database import SessionLocal, init_db, Producto, MovimientoInventario
from config import FLASK_HOST, FLASK_PORT, FLASK_DEBUG
from sqlalchemy import func
from sqlalchemy.orm import joinedload

app = Flask(__name__)
app.secret_key = "inventarios-cloud-demo"


@app.before_request
def setup_database():
    init_db()


@app.route("/")
def index():
    db = SessionLocal()
    total_productos = db.query(Producto).count()
    bajo_stock = db.query(Producto).filter(Producto.stock <= Producto.stock_minimo).count()
    valor_total = db.query(func.sum(Producto.stock * Producto.precio)).scalar() or 0
    movimientos = db.query(MovimientoInventario).count()
    db.close()

    return render_template(
        "index.html",
        total_productos=total_productos,
        bajo_stock=bajo_stock,
        valor_total=valor_total,
        movimientos=movimientos
    )


@app.route("/productos")
def productos():
    db = SessionLocal()
    data = db.query(Producto).order_by(Producto.id.desc()).all()
    db.close()
    return render_template("productos.html", productos=data)


@app.route("/productos/nuevo", methods=["GET", "POST"])
def nuevo_producto():
    if request.method == "POST":
        db = SessionLocal()
        producto = Producto(
            nombre=request.form["nombre"],
            categoria=request.form["categoria"],
            proveedor=request.form["proveedor"],
            stock=int(request.form["stock"]),
            stock_minimo=int(request.form["stock_minimo"]),
            precio=float(request.form["precio"])
        )
        db.add(producto)
        db.commit()
        db.close()
        flash("Producto creado correctamente.")
        return redirect(url_for("productos"))

    return render_template("nuevo_producto.html")


@app.route("/productos/<int:producto_id>/eliminar")
def eliminar_producto(producto_id):
    db = SessionLocal()
    producto = db.query(Producto).filter(Producto.id == producto_id).first()
    if producto:
        db.delete(producto)
        db.commit()
        flash("Producto eliminado.")
    db.close()
    return redirect(url_for("productos"))


@app.route("/movimientos", methods=["GET", "POST"])
def movimientos():
    db = SessionLocal()

    if request.method == "POST":
        producto_id = int(request.form["producto_id"])
        tipo = request.form["tipo"]
        cantidad = int(request.form["cantidad"])
        observacion = request.form["observacion"]

        producto = db.query(Producto).filter(Producto.id == producto_id).first()

        if producto:
            if tipo == "entrada":
                producto.stock += cantidad
            elif tipo == "salida":
                if producto.stock >= cantidad:
                    producto.stock -= cantidad
                else:
                    flash("No hay stock suficiente para registrar la salida.")
                    db.close()
                    return redirect(url_for("movimientos"))

            movimiento = MovimientoInventario(
                producto_id=producto_id,
                tipo=tipo,
                cantidad=cantidad,
                observacion=observacion
            )
            db.add(movimiento)
            db.commit()
            flash("Movimiento registrado correctamente.")

    productos = db.query(Producto).order_by(Producto.nombre.asc()).all()

    movimientos = (
        db.query(MovimientoInventario)
        .options(joinedload(MovimientoInventario.producto))
        .order_by(MovimientoInventario.fecha.desc())
        .limit(30)
        .all()
    )

    db.close()

    return render_template(
        "movimientos.html",
        productos=productos,
        movimientos=movimientos
    )


@app.route("/dashboard")
def dashboard():
    db = SessionLocal()

    valor_total = db.query(func.sum(Producto.stock * Producto.precio)).scalar() or 0
    bajo_stock = db.query(Producto).filter(Producto.stock <= Producto.stock_minimo).all()

    categorias = (
        db.query(
            Producto.categoria,
            func.count(Producto.id).label("total_productos"),
            func.sum(Producto.stock).label("stock_total"),
            func.sum(Producto.stock * Producto.precio).label("valor_categoria")
        )
        .group_by(Producto.categoria)
        .all()
    )

    salidas = (
        db.query(
            Producto.nombre,
            func.sum(MovimientoInventario.cantidad).label("total_salidas")
        )
        .join(MovimientoInventario)
        .filter(MovimientoInventario.tipo == "salida")
        .group_by(Producto.nombre)
        .order_by(func.sum(MovimientoInventario.cantidad).desc())
        .limit(10)
        .all()
    )

    db.close()

    return render_template(
        "dashboard.html",
        valor_total=valor_total,
        bajo_stock=bajo_stock,
        categorias=categorias,
        salidas=salidas
    )


@app.route("/proximamente")
def proximamente():
    return render_template("proximamente.html")


if __name__ == "__main__":
    app.run(host=FLASK_HOST, port=FLASK_PORT, debug=FLASK_DEBUG)
