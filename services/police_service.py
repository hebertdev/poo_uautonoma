from services.db_context import get_db_connection
from models.police import Policia

class PoliceService:
    @staticmethod
    def create_police(nombre, apellido, dni, email, cip, rango, unidad):
        with get_db_connection() as conn:
            cursor = conn.cursor()
            
            # 1. Check if person exists
            cursor.execute("SELECT id FROM person WHERE dni = ?", (dni,))
            person_row = cursor.fetchone()
            
            if person_row:
                person_id = person_row['id']
            else:
                cursor.execute(
                    "INSERT INTO person (nombre, apellido, dni, email) VALUES (?, ?, ?, ?)",
                    (nombre, apellido, dni, email)
                )
                person_id = cursor.lastrowid
            
            # 2. Insert into police
            # We map 'rango' to 'badge' column as guessed from context
            cursor.execute(
                "INSERT INTO police (person_id, cip, badge, unit, status, qualifications) VALUES (?, ?, ?, ?, ?, ?)",
                (person_id, cip, rango, unidad, "ACTIVO", 0.0)
            )
            
            return Policia(cip, nombre, apellido, dni, rango, unidad)

    @staticmethod
    def get_police_by_cip(cip):
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT p.nombre, p.apellido, p.dni, po.cip, po.badge, po.unit
                FROM police po
                JOIN person p ON po.person_id = p.id
                WHERE po.cip = ?
            """, (cip,))
            
            row = cursor.fetchone()
            if row:
                return Policia(
                    id_policia=row['cip'],
                    nombre=row['nombre'],
                    apellido=row['apellido'],
                    dni=row['dni'],
                    rango=row['badge'],
                    unidad=row['unit']
                )
            return None

    @staticmethod
    def get_internal_id_by_cip(cip):
        """Helper to get the database integer ID from the CIP string"""
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT id FROM police WHERE cip = ?", (cip,))
            row = cursor.fetchone()
            return row['id'] if row else None
