from services.db_context import get_db_connection
from models.user import Usuario

class UserService:
    @staticmethod
    def create_user(nombre, apellido, dni, email, district=None):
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
            
            # 2. Insert into citizen
            cursor.execute(
                "INSERT INTO citizen (person_id, district) VALUES (?, ?)",
                (person_id, district)
            )
            
            return Usuario(nombre, apellido, dni, email)

    @staticmethod
    def get_user_by_dni(dni):
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT p.nombre, p.apellido, p.dni, p.email
                FROM citizen c
                JOIN person p ON c.person_id = p.id
                WHERE p.dni = ?
            """, (dni,))
            
            row = cursor.fetchone()
            if row:
                return Usuario(
                    nombre=row['nombre'],
                    apellido=row['apellido'],
                    dni=row['dni'],
                    email=row['email']
                )
            return None

    @staticmethod
    def get_internal_id_by_dni(dni):
        """Helper to get the database integer ID from the DNI"""
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT c.id 
                FROM citizen c
                JOIN person p ON c.person_id = p.id
                WHERE p.dni = ?
            """, (dni,))
            row = cursor.fetchone()
            return row['id'] if row else None
