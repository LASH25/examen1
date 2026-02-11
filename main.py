from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy import create_engine, Column, Integer, String, ForeignKey
from sqlalchemy.orm import sessionmaker, Session, declarative_base
from pydantic import BaseModel
from typing import List

# -------------------- CONFIGURACIÓN APP --------------------
app = FastAPI(
    title="Taller Mecánico API",
    description="API para la gestión de taller",
    version="1.0"
)

# -------------------- CONFIGURACIÓN BD --------------------
SQLALCHEMY_DATABASE_URL = "sqlite:///./taller.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# -------------------- MODELOS --------------------
class Cliente(Base):
    __tablename__ = "clientes"
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String)
    email = Column(String)
    telefono = Column(String)

class Vehiculo(Base):
    __tablename__ = "vehiculos"
    id = Column(Integer, primary_key=True, index=True)
    marca = Column(String)
    modelo = Column(String)
    cliente_id = Column(Integer, ForeignKey("clientes.id"))

class Orden(Base):
    __tablename__ = "ordenes"
    id = Column(Integer, primary_key=True, index=True)
    descripcion = Column(String)
    vehiculo_id = Column(Integer, ForeignKey("vehiculos.id"))

Base.metadata.create_all(bind=engine)

# -------------------- SCHEMAS --------------------
class ClienteCreate(BaseModel):
    nombre: str
    email: str
    telefono: str

class VehiculoCreate(BaseModel):
    marca: str
    modelo: str
    cliente_id: int

class OrdenCreate(BaseModel):
    descripcion: str
    vehiculo_id: int

# -------------------- ENDPOINTS CLIENTES --------------------
@app.get("/clientes", tags=["Clientes"])
def leer_clientes(db: Session = Depends(get_db)):
    return db.query(Cliente).all()

@app.post("/clientes", tags=["Clientes"])
def crear_cliente(cliente: ClienteCreate, db: Session = Depends(get_db)):
    nuevo = Cliente(**cliente.dict())
    db.add(nuevo)
    db.commit()
    db.refresh(nuevo)
    return nuevo

# -------------------- ENDPOINTS VEHICULOS --------------------
@app.post("/vehiculos", tags=["Vehiculos"])
def crear_vehiculo(vehiculo: VehiculoCreate, db: Session = Depends(get_db)):
    nuevo = Vehiculo(**vehiculo.dict())
    db.add(nuevo)
    db.commit()
    db.refresh(nuevo)
    return nuevo

# -------------------- ENDPOINTS ORDENES --------------------
@app.post("/ordenes", tags=["Ordenes"])
def crear_orden(orden: OrdenCreate, db: Session = Depends(get_db)):
    nueva = Orden(**orden.dict())
    db.add(nueva)
    db.commit()
    db.refresh(nueva)
    return nueva

