from models.base import Persona

class Policia(Persona):
    def __init__(self, id_policia, nombre, apellido, dni, rango, unidad):
        super().__init__(nombre, apellido, dni)
        self.__id_policia = id_policia
        self.__rango = rango
        self.__unidad = unidad
        # Note: We don't store interventions in memory anymore to ensure we always get fresh data from DB
    
    def get_intervenciones(self):
        from services.intervention_service import InterventionService
        return InterventionService.get_interventions_by_police(self.__id_policia)
    
    def get_valoracion_promedio(self):
        intervenciones = self.get_intervenciones()
        if not intervenciones:
            return 0.0
        
        total_puntuacion = sum(intervencion.get_puntuacion() for intervencion in intervenciones)
        return round(total_puntuacion / len(intervenciones), 2)
    
    def agregar_intervencion(self, intervencion):
        from services.intervention_service import InterventionService
        # Save to DB
        InterventionService.create_intervention(
            self.__id_policia,
            intervencion.get_usuario().get_dni(),
            intervencion.get_descripcion(),
            intervencion.get_puntuacion(),
            intervencion.get_evidencia()
        )
    
    def get_id_policia(self):
        return self.__id_policia
    
    def get_rango(self):
        return self.__rango
    
    def get_unidad(self):
        return self.__unidad
    
    def obtener_estadisticas(self):
        """Retorna un diccionario con las estadísticas del policía"""
        intervenciones = self.get_intervenciones()
        total_intervenciones = len(intervenciones)
        intervenciones_buenas = sum(1 for i in intervenciones if i.get_puntuacion() >= 4)
        intervenciones_malas = sum(1 for i in intervenciones if i.get_puntuacion() <= 2)
        
        return {
            'total_intervenciones': total_intervenciones,
            'valoracion_promedio': self.get_valoracion_promedio(),
            'intervenciones_buenas': intervenciones_buenas,
            'intervenciones_malas': intervenciones_malas
        }

    def mostrar_informacion(self):
        stats = self.obtener_estadisticas()
        print(f"\n{'='*50}")
        print(f"ID: {self.__id_policia}")
        print(f"Nombre: {self.get_nombre_completo()}")
        print(f"Rango: {self.__rango}")
        print(f"Unidad: {self.__unidad}")
        print(f"Total de intervenciones: {stats['total_intervenciones']}")
        print(f"Valoración promedio: {stats['valoracion_promedio']}/5")
        print(f"Intervenciones buenas: {stats['intervenciones_buenas']}")
        print(f"Intervenciones malas: {stats['intervenciones_malas']}")
        print(f"{'='*50}\n")
    
    def __str__(self):
        return f"Policía {self.__id_policia}: {self.get_nombre_completo()} - {self.__rango}"
