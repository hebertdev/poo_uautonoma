from services.db_context import get_db_connection
from services.user_service import UserService
from services.police_service import PoliceService
from services.intervention_service import InterventionService


class BadgeService:
    @staticmethod
    def _ensure_tables(cursor):
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS badge_blacklist (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                badge      TEXT NOT NULL UNIQUE,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            );
            """
        )
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS badge_blacklist_reports (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                badge_id   INTEGER NOT NULL,
                citizen_id INTEGER NOT NULL,
                description TEXT NOT NULL,
                puntuacion  INTEGER NOT NULL CHECK (puntuacion BETWEEN 1 AND 5),
                created_at  TEXT DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (badge_id)   REFERENCES badge_blacklist(id) ON DELETE CASCADE,
                FOREIGN KEY (citizen_id) REFERENCES citizen(id)        ON DELETE CASCADE
            );
            """
        )

    @staticmethod
    def report_badge(badge, dni_usuario, descripcion, puntuacion):
        user_internal_id = UserService.get_internal_id_by_dni(dni_usuario)
        if not user_internal_id:
            raise ValueError(f"Usuario con DNI {dni_usuario} no encontrado.")

        with get_db_connection() as conn:
            cursor = conn.cursor()
            BadgeService._ensure_tables(cursor)

            cursor.execute("SELECT id FROM badge_blacklist WHERE badge = ?", (badge,))
            row = cursor.fetchone()
            if row:
                badge_id = row["id"]
            else:
                cursor.execute(
                    "INSERT INTO badge_blacklist (badge) VALUES (?)",
                    (badge,)
                )
                badge_id = cursor.lastrowid

            cursor.execute(
                """
                INSERT INTO badge_blacklist_reports (badge_id, citizen_id, description, puntuacion)
                VALUES (?, ?, ?, ?)
                """,
                (badge_id, user_internal_id, descripcion, puntuacion)
            )

        police = PoliceService.get_police_by_cip(badge)
        if not police:
            police = PoliceService.create_police(
                nombre="Desconocido",
                apellido=f"Marbete {badge}",
                dni=f"M-{badge}",
                email=None,
                cip=badge,
                rango="SIN_DATOS",
                unidad="DESCONOCIDA",
            )

        InterventionService.create_intervention(
            cip_policia=police.get_id_policia(),
            dni_usuario=dni_usuario,
            descripcion=descripcion,
            puntuacion=puntuacion,
            evidencia=None,
        )

    @staticmethod
    def get_reports_by_badge(badge):
        with get_db_connection() as conn:
            cursor = conn.cursor()
            BadgeService._ensure_tables(cursor)
            cursor.execute(
                "SELECT id FROM badge_blacklist WHERE badge = ?",
                (badge,)
            )
            row = cursor.fetchone()
            if not row:
                return []

            badge_id = row["id"]
            cursor.execute(
                """
                SELECT r.description, r.puntuacion, p.nombre, p.apellido
                FROM badge_blacklist_reports r
                JOIN citizen c   ON r.citizen_id = c.id
                JOIN person  p   ON c.person_id = p.id
                WHERE r.badge_id = ?
                """,
                (badge_id,)
            )
            return cursor.fetchall()
