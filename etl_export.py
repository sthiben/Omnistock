import os
import pandas as pd
from database import SessionLocal, Producto, MovimientoInventario, init_db

EXPORT_DIR = "exports"
EXPORT_FILE = os.path.join(EXPORT_DIR, "inventario_analytics.csv")


def export_analytics():
    init_db()
    os.makedirs(EXPORT_DIR, exist_ok=True)

    db = SessionLocal()

    productos = pd.read_sql(
        db.query(Producto).statement,
        db.bind
    )

    movimientos = pd.read_sql(
        db.query(MovimientoInventario).statement,
        db.bind
    )

    db.close()

    if movimientos.empty:
        productos["tipo"] = ""
        productos["cantidad_movimiento"] = 0
        productos["fecha"] = ""
        productos["valor_inventario"] = productos["stock"] * productos["precio"]
        productos.to_csv(EXPORT_FILE, index=False)
        print(f"Archivo exportado: {EXPORT_FILE}")
        return

    df = movimientos.merge(
        productos,
        left_on="producto_id",
        right_on="id",
        suffixes=("_mov", "_producto")
    )

    df["valor_movimiento"] = df["cantidad"] * df["precio"]
    df["valor_inventario"] = df["stock"] * df["precio"]
    df["estado_stock"] = df.apply(
        lambda row: "Bajo stock" if row["stock"] <= row["stock_minimo"] else "Stock normal",
        axis=1
    )

    columnas = [
        "producto_id",
        "nombre",
        "categoria",
        "proveedor",
        "stock",
        "stock_minimo",
        "precio",
        "tipo",
        "cantidad",
        "fecha",
        "observacion",
        "valor_movimiento",
        "valor_inventario",
        "estado_stock"
    ]

    df[columnas].to_csv(EXPORT_FILE, index=False)
    print(f"Archivo exportado: {EXPORT_FILE}")


if __name__ == "__main__":
    export_analytics()
