from database import init_db, SessionLocal, Producto, MovimientoInventario

init_db()
db = SessionLocal()

if db.query(Producto).count() == 0:
    productos = [
        Producto(nombre="Laptop Lenovo", categoria="Computadores", proveedor="Proveedor A", stock=10, stock_minimo=3, precio=2500000),
        Producto(nombre="Mouse inalámbrico", categoria="Accesorios", proveedor="Proveedor B", stock=30, stock_minimo=8, precio=45000),
        Producto(nombre="Teclado mecánico", categoria="Accesorios", proveedor="Proveedor B", stock=15, stock_minimo=5, precio=180000),
        Producto(nombre="Monitor 24 pulgadas", categoria="Pantallas", proveedor="Proveedor C", stock=8, stock_minimo=3, precio=720000),
        Producto(nombre="Disco SSD 1TB", categoria="Almacenamiento", proveedor="Proveedor D", stock=20, stock_minimo=6, precio=390000),
        Producto(nombre="Memoria RAM 16GB", categoria="Componentes", proveedor="Proveedor D", stock=18, stock_minimo=5, precio=260000),
        Producto(nombre="Router WiFi", categoria="Redes", proveedor="Proveedor E", stock=5, stock_minimo=4, precio=230000),
        Producto(nombre="Cable HDMI", categoria="Accesorios", proveedor="Proveedor F", stock=60, stock_minimo=15, precio=25000),
        Producto(nombre="Impresora multifuncional", categoria="Impresoras", proveedor="Proveedor G", stock=4, stock_minimo=2, precio=850000),
        Producto(nombre="Cámara web HD", categoria="Accesorios", proveedor="Proveedor H", stock=12, stock_minimo=5, precio=120000),
    ]

    db.add_all(productos)
    db.commit()

    for p in db.query(Producto).all():
        db.add(MovimientoInventario(producto_id=p.id, tipo="entrada", cantidad=p.stock, observacion="Carga inicial"))

    db.commit()
    print("Datos de prueba creados.")
else:
    print("La base de datos ya tiene productos.")

db.close()
