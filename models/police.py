from models.base import Persona


class Policia(Persona):
    def __init__(self, id_policia, nombre, apellido, dni, rango, unidad):
        super().__init__(nombre, apellido, dni)
        self.__id_policia = id_policia
        self.__rango = rango
        self.__unidad = unidad
        self.__intervenciones = [] 
        self.__valoracion_promedio = 0.0
    
    def get_intervenciones(self):
        return self.__intervenciones.copy() 
    
    def get_valoracion_promedio(self):
        return self.__valoracion_promedio
    
    def agregar_intervencion(self, intervencion):
        self.__intervenciones.append(intervencion)
        self.__calcular_valoracion_promedio()
    
    def get_id_policia(self):
        return self.__id_policia
    
    def get_rango(self):
        return self.__rango
    
    def get_unidad(self):
        return self.__unidad
    
    def __calcular_valoracion_promedio(self):
        """Calcula la valoración promedio de todas las intervenciones"""
        if not self.__intervenciones:
            self.__valoracion_promedio = 0.0
            return
        
        total_puntuacion = sum(intervencion.get_puntuacion() for intervencion in self.__intervenciones)
        self.__valoracion_promedio = round(total_puntuacion / len(self.__intervenciones), 2)
    
    def obtener_estadisticas(self):
        """Retorna un diccionario con las estadísticas del policía"""
        total_intervenciones = len(self.__intervenciones)
        intervenciones_buenas = sum(1 for i in self.__intervenciones if i.get_puntuacion() >= 4)
        intervenciones_malas = sum(1 for i in self.__intervenciones if i.get_puntuacion() <= 2)
        
        return {
            'total_intervenciones': total_intervenciones,
            'valoracion_promedio': self.__valoracion_promedio,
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
