from models.interfaces import IMostrable

class Persona(IMostrable):
    def __init__(self, nombre, apellido, dni):
        self._nombre = nombre
        self._apellido = apellido
        self._dni = dni
    
    def get_nombre_completo(self):
        """Retorna el nombre completo"""
        return f"{self._nombre} {self._apellido}"
    
    def get_dni(self):
        """Retorna el DNI"""
        return self._dni
    
    def mostrar_info_basica(self):
        """Muestra información básica de la persona"""
        print(f"Nombre: {self.get_nombre_completo()}")
        print(f"DNI: {self._dni}")


