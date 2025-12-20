from services.db_context import get_db_connection
from models.intervencion import Intervencion
from services.police_service import PoliceService
from services.user_service import UserService

class InterventionService:
    @staticmethod
    def create_intervention(cip_policia, dni_usuario, descripcion, puntuacion, evidencia=None):
        police_internal_id = PoliceService.get_internal_id_by_cip(cip_policia)
        user_internal_id = UserService.get_internal_id_by_dni(dni_usuario)
        
        if not police_internal_id:
            raise ValueError(f"Policía con CIP {cip_policia} no encontrado.")
        if not user_internal_id:
            raise ValueError(f"Usuario con DNI {dni_usuario} no encontrado.")
            
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                INSERT INTO interventions (citizen_id, police_id, description, evidence, puntuacion)
                VALUES (?, ?, ?, ?, ?)
                """,
                (user_internal_id, police_internal_id, descripcion, evidencia, puntuacion)
            )
            
            # We need to return an Intervencion object. 
            # Note: Intervencion constructor expects objects or at least IDs.
            # The current Intervencion model uses objects or IDs?
            # Let's check Intervencion.__init__: def __init__(self, id_policia, usuario, descripcion, puntuacion):
            # It seems 'usuario' is expected to be an object because it calls usuario.get_nombre_completo() in mostrar_detalle.
            
            user_obj = UserService.get_user_by_dni(dni_usuario)
            
            intervention = Intervencion(cip_policia, user_obj, descripcion, puntuacion)
            if evidencia:
                intervention.set_evidencia(evidencia)
            return intervention

    @staticmethod
    def get_interventions_by_police(cip_policia):
        police_internal_id = PoliceService.get_internal_id_by_cip(cip_policia)
        if not police_internal_id:
            return []
            
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT i.description, i.puntuacion, i.evidence, p_user.dni as user_dni
                FROM interventions i
                JOIN citizen c ON i.citizen_id = c.id
                JOIN person p_user ON c.person_id = p_user.id
                WHERE i.police_id = ?
            """, (police_internal_id,))
            
            interventions = []
            for row in cursor.fetchall():
                user_obj = UserService.get_user_by_dni(row['user_dni'])
                intervention = Intervencion(cip_policia, user_obj, row['description'], row['puntuacion'])
                if row['evidence']:
                    intervention.set_evidencia(row['evidence'])
                interventions.append(intervention)
            
            return interventions

    @staticmethod
    def get_interventions_by_citizen(dni_usuario):
        user_internal_id = UserService.get_internal_id_by_dni(dni_usuario)
        if not user_internal_id:
            return []
            
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT i.description, i.puntuacion, i.evidence, po.cip, p_police.nombre, p_police.apellido
                FROM interventions i
                JOIN police po ON i.police_id = po.id
                JOIN person p_police ON po.person_id = p_police.id
                WHERE i.citizen_id = ?
            """, (user_internal_id,))
            
            interventions = []
            # We need to create Intervencion objects.
            # Intervencion needs id_policia, usuario, descripcion, puntuacion
            # But here we are fetching for a user, so we know the user.
            # But the Intervencion object expects a User object as the second argument.
            # We can fetch the user once.
            
            user_obj = UserService.get_user_by_dni(dni_usuario)
            
            for row in cursor.fetchall():
                # We only have CIP here. Intervencion constructor takes id_policia (CIP).
                intervention = Intervencion(row['cip'], user_obj, row['description'], row['puntuacion'])
                if row['evidence']:
                    intervention.set_evidencia(row['evidence'])
                interventions.append(intervention)
            
            return interventions
