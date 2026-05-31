from sqlalchemy import (
    create_engine,
    Column,
    Integer,
    String,
    Float,
    DateTime,
    ForeignKey
)
from sqlalchemy.orm import declarative_base, sessionmaker, relationship
from datetime import datetime
from config import DATABASE_URL

engine = create_engine(
    DATABASE_URL,
    echo=False,
    future=True
)

SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)

Base = declarative_base()


class Producto(Base):
    __tablename__ = "productos"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100), nullable=False)
    categoria = Column(String(80), nullable=False)
    proveedor = Column(String(100), nullable=True)
    stock = Column(Integer, default=0)
    stock_minimo = Column(Integer, default=5)
    precio = Column(Float, default=0.0)

    movimientos = relationship(
        "MovimientoInventario",
        back_populates="producto",
        cascade="all, delete-orphan"
    )


class MovimientoInventario(Base):
    __tablename__ = "movimientos_inventario"

    id = Column(Integer, primary_key=True, index=True)
    producto_id = Column(Integer, ForeignKey("productos.id"), nullable=False)
    tipo = Column(String(20), nullable=False)  # entrada o salida
    cantidad = Column(Integer, nullable=False)
    fecha = Column(DateTime, default=datetime.utcnow)
    observacion = Column(String(200), nullable=True)

    producto = relationship("Producto", back_populates="movimientos")


def init_db():
    Base.metadata.create_all(bind=engine)
