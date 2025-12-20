from models.base import Persona

class Usuario(Persona):
    
    total_usuarios = 0
    
    def __init__(self, nombre, apellido, dni, email):
        super().__init__(nombre, apellido, dni)
        self.__email = email
        # No stored interventions in memory, fetching from DB
        self.__id_usuario = self.__generar_id_usuario()
        Usuario.total_usuarios += 1
    
    def __generar_id_usuario(self):
        """Método privado para generar ID de usuario"""
        return f"USR-{self._dni}"
    

    def get_intervenciones_registradas(self):
        """Retorna las intervenciones registradas por el usuario"""
        from services.intervention_service import InterventionService
        return InterventionService.get_interventions_by_citizen(self._dni)
    

    def registrar_intervencion(self, intervencion):
        from services.intervention_service import InterventionService
        InterventionService.create_intervention(
            intervencion.get_id_policia(),
            self._dni,
            intervencion.get_descripcion(),
            intervencion.get_puntuacion(),
            intervencion.get_evidencia()
        )
    
    def obtener_total_registros(self):
        """Retorna el total de intervenciones registradas por el usuario"""
        return len(self.get_intervenciones_registradas())
    
    # Sobrescritura de método (polimorfismo)
    def mostrar_info_basica(self):
        super().mostrar_info_basica()  # Llama al método del padre
        print(f"Email: {self.__email}")
        print(f"ID Usuario: {self.__id_usuario}")
        print(f"Intervenciones registradas: {self.obtener_total_registros()}")
    
    def __str__(self):
        return f"Usuario: {self.get_nombre_completo()} ({self.__id_usuario})"
