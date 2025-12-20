from models import Intervencion
from services.police_service import PoliceService
from services.user_service import UserService
import import_sqlite

class SistemaIntervenciones:
   
    def __init__(self):
        """Constructor del sistema"""
        # Ensure DB is ready
        try:
            import_sqlite.inicializar_bd()
        except Exception:
            pass # Ignore if already exists

        self.__usuario_logueado = None
        # self.__policias = [] # Removed in favor of DB
        # self.__intervenciones = [] # Removed in favor of DB
        self.__cargar_usuario_logueado()
        # self.__cargar_policias() # Removed
    
    def __cargar_usuario_logueado(self):
        """Carga el usuario logueado desde la BD"""
        # DNI del usuario que se asume logueado en el sistema
        dni_logueado = "87654321" 
        
        # Intentar obtener de la BD
        self.__usuario_logueado = UserService.get_user_by_dni(dni_logueado)
        
        # Si no existe, crear uno por defecto (para evitar errores en flujo)
        if not self.__usuario_logueado:
            print("\nUsuario logueado no encontrado en BD. Creando usuario por defecto...")
            self.__usuario_logueado = UserService.create_user(
                "Hebert", "Villafuerte C", dni_logueado, "hebert.villafuerte@email.com", "Distrito Central"
            )
            
        print(f"\nUsuario logueado: {self.__usuario_logueado.get_nombre_completo()}")
    
    def agregar_intervencion(self):
        """Permite al usuario logueado agregar una intervencion sobre un policia"""
        print("\n--- AGREGAR INTERVENCION ---")
        print(f"Usuario: {self.__usuario_logueado.get_nombre_completo()}")
        
        cip = input("\nIngrese el CIP del policía a intervenir: ").strip().upper()
        policia_seleccionado = PoliceService.get_police_by_cip(cip)
        
        if not policia_seleccionado:
            print(f"No se encontró un policía con el CIP {cip}")
            return
            
        # Mostrar info del policía encontrado
        print(f"Policía seleccionado: {policia_seleccionado.get_nombre_completo()} ({policia_seleccionado.get_rango()})")
        
        # Solicitar detalles de la intervencion
        descripcion = input("\nDescripcion de la intervencion: ")
        
        try:
            puntuacion = int(input("Puntuacion (1-5): "))
        except ValueError:
            print("Puntuacion invalida. Se asignara 3 por defecto.")
            puntuacion = 3
        
        # Crear la intervencion
        intervencion = Intervencion(
            policia_seleccionado.get_id_policia(),
            self.__usuario_logueado,
            descripcion,
            puntuacion
        )
        
        # Agregar la intervencion (persiste en DB gracias a los cambios anteriores)
        try:
            policia_seleccionado.agregar_intervencion(intervencion)
            # self.__usuario_logueado.registrar_intervencion(intervencion) # Optional if logic requires manual linking, but usually handled by DB queries
            print(f"\nIntervencion registrada exitosamente: {intervencion.get_id_intervencion()}")
        except Exception as e:
            print(f"Error al registrar intervención: {e}")

    def ver_policia(self):
        # This method seems less relevant now if we search by CIP, but we could list all if we implemented a getAll method in service.
        # For now, let's just use search by CIP logic or remove. 
        # The user specifically asked about "validar policia".
        print("Funcionalidad 'ver todos' no implementada con DB masiva. Use 'Validar Policía' para buscar uno específico.")
    
    
    def validar_policia(self):
        """Busca y valida un policia por su CIP"""
        cip = input("\nIngrese el CIP del policia: ").strip().upper()
        
        policia_encontrado = PoliceService.get_police_by_cip(cip)
        
        if policia_encontrado:
            print("\n" + "="*50)
            print("POLICIA ENCONTRADO")
            print("="*50)
            stats = policia_encontrado.obtener_estadisticas()
            print(f"CIP: {policia_encontrado.get_id_policia()}")
            print(f"Nombre: {policia_encontrado.get_nombre_completo()}")
            print(f"Grado: {policia_encontrado.get_rango()}")
            print(f"Unidad: {policia_encontrado.get_unidad()}")
            print(f"Total de intervenciones: {stats['total_intervenciones']}")
            print(f"Calificación promedio: {stats['valoracion_promedio']}/5")
            print(f"Intervenciones buenas (4-5): {stats['intervenciones_buenas']}")
            print(f"Intervenciones malas (1-2): {stats['intervenciones_malas']}")
            print("="*50)
        else:
            print(f"\nNo se encontró ningún policía con el CIP: {cip}")
    
    def listar_intervenciones(self):
        """Lista todas las intervenciones del sistema"""
        if not self.__intervenciones:
            print("\nNo hay intervenciones registradas.")
            return
        
        print("\n--- TODAS LAS INTERVENCIONES ---")
        for intervencion in self.__intervenciones:
            intervencion.mostrar_detalle()
    
    def mostrar_menu(self):
        """Muestra el menu principal"""
        print("\n" + "="*50)
        print("SISTEMA DE INTERVENCIONES POLICIALES")
        print("="*50)
        print("1. Registrar Intervencion")
        print("2. Validar Policia")
        print("0. Salir")
        print("="*50)
    
    def ejecutar(self):
        """Ejecuta el programa principal"""
        print("\nBienvenido al Sistema de Intervenciones Policiales")
        
        while True:
            self.mostrar_menu()
            
            try:
                opcion = input("\nSeleccione una opcion: ")
                
                if opcion == "1":
                    self.agregar_intervencion()
                elif opcion == "2":
                    self.validar_policia()
                elif opcion == "0":
                    print("\nGracias por usar el sistema. Hasta luego!")
                    break
                else:
                    print("\nOpcion invalida. Intente nuevamente.")
            
            except KeyboardInterrupt:
                print("\n\nPrograma interrumpido. Hasta luego!")
                break
            except Exception as e:
                print(f"\nError: {e}")


def main():
    """Funcion principal"""
    sistema = SistemaIntervenciones()
    sistema.ejecutar()


if __name__ == "__main__":
    main()
