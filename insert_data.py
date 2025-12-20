import sqlite3
from pathlib import Path
from services.police_service import PoliceService
from services.user_service import UserService
from services.db_context import get_db_connection
import import_sqlite

def inicializar_base_datos():
    """Inicializa la base de datos si no existe."""
    try:
        import_sqlite.inicializar_bd()
    except sqlite3.OperationalError as e:
        if "already exists" in str(e):
            print("La base de datos ya está inicializada.")
        else:
            print(f"Advertencia al inicializar BD: {e}")

def registrar_ciudadanos():
    """Registra ciudadanos de prueba y el usuario logueado."""
    print("\n--- Insertando Ciudadanos ---")
    
    # 1. Registrar usuario principal (Usuario Logueado)
    usuario_principal = {
        "nombre": "Hebert", 
        "apellido": "Villafuerte C",
        "dni": "87654321", 
        "email": "hebert.villafuerte@email.com",
        "district": "Distrito Central"
    }

    try:
        if not UserService.get_user_by_dni(usuario_principal["dni"]):
            UserService.create_user(
                nombre=usuario_principal["nombre"],
                apellido=usuario_principal["apellido"],
                dni=usuario_principal["dni"],
                email=usuario_principal["email"],
                district=usuario_principal["district"]
            )
            print(f"Usuario logueado creado: {usuario_principal['nombre']} {usuario_principal['apellido']}")
        else:
            print(f"Usuario logueado {usuario_principal['nombre']} ya existe en BD.")
    except Exception as e:
        print(f"Error al crear usuario logueado: {e}")

    # 2. Registrar otros ciudadanos de prueba
    ciudadanos_prueba = [
        {
            "nombre": "Maria", "apellido": "Lopez", 
            "dni": "10000001", "email": "maria.lopez@email.com", "district": "Miraflores"
        },
        {
            "nombre": "Jose", "apellido": "Quispe", 
            "dni": "10000002", "email": "jose.quispe@email.com", "district": "San Isidro"
        },
        {
            "nombre": "Rosa", "apellido": "Diaz", 
            "dni": "10000003", "email": "rosa.diaz@email.com", "district": "Surco"
        }
    ]

    for data in ciudadanos_prueba:
        try:
            if not UserService.get_user_by_dni(data["dni"]):
                UserService.create_user(
                    nombre=data["nombre"],
                    apellido=data["apellido"],
                    dni=data["dni"],
                    email=data["email"],
                    district=data["district"]
                )
                print(f"Ciudadano de prueba creado: {data['nombre']} {data['apellido']}")
            else:
                print(f"Ciudadano {data['nombre']} {data['apellido']} ya existe.")
        except Exception as e:
            print(f"Error al crear ciudadano {data['nombre']}: {e}")

def registrar_policias():
    """Registra policías de prueba."""
    print("\n--- Insertando Policías ---")
    datos_policias = [
        {
            "nombre": "Juan", "apellido": "Pérez", 
            "dni": "40000001", "email": "juan.perez@policia.gob.pe", 
            "cip": "90000001", "rango": "Suboficial", "unidad": "Tránsito"
        },
        {
            "nombre": "Ana", "apellido": "García", 
            "dni": "40000002", "email": "ana.garcia@policia.gob.pe", 
            "cip": "90000002", "rango": "Teniente", "unidad": "Investigación Criminal"
        },
        {
            "nombre": "Carlos", "apellido": "Mendoza", 
            "dni": "40000003", "email": "carlos.mendoza@policia.gob.pe", 
            "cip": "90000003", "rango": "Capitán", "unidad": "Comisaría Central"
        },
        {
            "nombre": "Lucía", "apellido": "Torres", 
            "dni": "40000004", "email": "lucia.torres@policia.gob.pe", 
            "cip": "90000004", "rango": "Mayor", "unidad": "Inteligencia"
        },
        {
            "nombre": "Miguel", "apellido": "Ruiz", 
            "dni": "40000005", "email": "miguel.ruiz@policia.gob.pe", 
            "cip": "90000005", "rango": "Comandante", "unidad": "Operaciones Especiales"
        }
    ]

    for data in datos_policias:
        try:
            existing = PoliceService.get_police_by_cip(data["cip"])
            if existing:
                print(f"El policía {data['nombre']} {data['apellido']} (CIP: {data['cip']}) ya existe.")
            else:
                policia = PoliceService.create_police(
                    nombre=data["nombre"],
                    apellido=data["apellido"],
                    dni=data["dni"],
                    email=data["email"],
                    cip=data["cip"],
                    rango=data["rango"],
                    unidad=data["unidad"]
                )
                print(f"Policía creado exitosamente: {policia}")
        except Exception as e:
            print(f"Error al crear policía {data['nombre']} {data['apellido']}: {e}")

def main():
    inicializar_base_datos()
    registrar_ciudadanos()
    registrar_policias()

if __name__ == "__main__":
    main()
