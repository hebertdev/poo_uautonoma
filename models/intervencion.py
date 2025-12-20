class Intervencion:
    def __init__(self, id_policia, usuario, descripcion, puntuacion, id_intervencion=None):
        self.__id_intervencion = id_intervencion
        self.__id_policia = id_policia
        self.__usuario = usuario
        self.__descripcion = descripcion
        self.__puntuacion = self.__validar_puntuacion(puntuacion)
        self.__evidencia = None  
    
    def __validar_puntuacion(self, puntuacion):
        """Valida que la puntuacion este entre 1 y 5"""
        if puntuacion < 1:
            return 1
        elif puntuacion > 5:
            return 5
        return puntuacion
    
    # Getters
    def get_id_intervencion(self):
        """Retorna el ID de la intervencion"""
        return self.__id_intervencion
    
    def get_id_policia(self):
        return self.__id_policia

    def get_descripcion(self):
        return self.__descripcion
        
    def get_usuario(self):
        return self.__usuario
        
    def get_evidencia(self):
        return self.__evidencia
    
    def get_puntuacion(self):
        """Retorna la puntuacion de la intervencion"""
        return self.__puntuacion
    
    # Setters
    def set_evidencia(self, evidencia):
        """Establece la evidencia de la intervencion"""
        self.__evidencia = evidencia
    
    def mostrar_detalle(self):
        """Muestra el detalle completo de la intervencion"""
        print(f"\n{'='*50}")
        print(f"ID Intervencion: {self.__id_intervencion}")
        print(f"Policia: {self.__id_policia}")
        print(f"Usuario: {self.__usuario.get_nombre_completo()}")
        print(f"Descripcion: {self.__descripcion}")
        print(f"Puntuacion: {self.__puntuacion}/5")
        print(f"Evidencia: {self.__evidencia if self.__evidencia else 'Sin evidencia'}")
        print(f"{'='*50}\n")
    
    def __str__(self):
        """Representacion en string del objeto"""
        return f"{self.__id_intervencion} - Policia: {self.__id_policia} - Puntuacion: {self.__puntuacion}/5"
