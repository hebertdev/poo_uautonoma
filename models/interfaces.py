from abc import ABC, abstractmethod

class IMostrable(ABC):
    """
    Interfaz que define el contrato para objetos que pueden mostrar su información básica.
    """
    
    @abstractmethod
    def mostrar_info_basica(self):
        """Método abstracto que debe ser implementado por las clases concretas"""
        pass
