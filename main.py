import json
import os
from models import Usuario, Policia, Intervencion


class SistemaIntervenciones:
   
    def __init__(self):
        """Constructor del sistema"""
        self.__usuario_logueado = None
        self.__policias = []
        self.__intervenciones = []
        self.__cargar_usuario_logueado()
        self.__cargar_policias()
    
    def __cargar_usuario_logueado(self):
        """Carga el usuario logueado desde el archivo JSON"""
        ruta_json = os.path.join('data', 'usuario_logueado.json')
        
        try:
            with open(ruta_json, 'r', encoding='utf-8') as archivo:
                datos = json.load(archivo)
                self.__usuario_logueado = Usuario(
                    datos['nombre'],
                    datos['apellido'],
                    datos['dni'],
                    datos['email']
                )
                print(f"\nUsuario logueado: {self.__usuario_logueado.get_nombre_completo()}")
        except FileNotFoundError:
            print("\nError: No se encontro el archivo de usuario logueado.")
            print("Creando usuario por defecto...")
            self.__usuario_logueado = Usuario("Usuario", "Demo", "00000000", "demo@email.com")
        except Exception as e:
            print(f"\nError al cargar usuario: {e}")
            self.__usuario_logueado = Usuario("Usuario", "Demo", "00000000", "demo@email.com")
    
    def __cargar_policias(self):
        """Carga los policias desde el archivo JSON"""
        ruta_json = os.path.join('data', 'police.json')
        
        try:
            with open(ruta_json, 'r', encoding='utf-8') as archivo:
                datos = json.load(archivo)
                for policia_data in datos:
                    policia = Policia(
                        policia_data['cip'],
                        policia_data['nombre'],
                        policia_data['apellido'],
                        policia_data['dni'],
                        policia_data['rango'],
                        policia_data['unidad']
                    )
                    self.__policias.append(policia)
                print(f"Se cargaron {len(self.__policias)} policias desde el archivo.")
        except FileNotFoundError:
            print("\nNo se encontro el archivo de policias. Puede registrar policias manualmente.")
        except Exception as e:
            print(f"\nError al cargar policias: {e}")
    
    
    def agregar_intervencion(self):
        """Permite al usuario logueado agregar una intervencion sobre un policia"""
        print("\n--- AGREGAR INTERVENCION ---")
        print(f"Usuario: {self.__usuario_logueado.get_nombre_completo()}")
        
        # Verificar que haya policias
        if not self.__policias:
            print("No hay policias registrados. Registre un policia primero.")
            return
        
        # Mostrar policias disponibles
        print("\nPolicias disponibles:")
        for i, policia in enumerate(self.__policias, 1):
            stats = policia.obtener_estadisticas()
            print(f"{i}. CIP: {policia.get_id_policia()} | {policia.get_nombre_completo()} | Grado: {policia.get_rango()}")
            print(f"   Intervenciones: {stats['total_intervenciones']} | Calificación: {stats['valoracion_promedio']}/5")
        
        try:
            opcion_policia = int(input("\nSeleccione numero de policia: ")) - 1
            if opcion_policia < 0 or opcion_policia >= len(self.__policias):
                print("Opcion invalida")
                return
            policia_seleccionado = self.__policias[opcion_policia]
        except ValueError:
            print("Entrada invalida")
            return
        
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
        
        # Agregar la intervencion a las listas correspondientes
        self.__intervenciones.append(intervencion)
        policia_seleccionado.agregar_intervencion(intervencion)
        self.__usuario_logueado.registrar_intervencion(intervencion)
        
        print(f"\nIntervencion registrada exitosamente: {intervencion.get_id_intervencion()}")
    
    def ver_policia(self):
        if not self.__policias:
            print("\nNo hay policias registrados.")
            return
        
        print("\n--- POLICIAS REGISTRADOS ---")
        for i, policia in enumerate(self.__policias, 1):
            print(f"{i}. {policia.get_nombre_completo()} - {policia.get_id_policia()}")
        
        try:
            opcion = int(input("\nSeleccione numero de policia: ")) - 1
            if opcion < 0 or opcion >= len(self.__policias):
                print("Opcion invalida")
                return
            
            self.__policias[opcion].mostrar_informacion()
        except ValueError:
            print("Entrada invalida")
    
    
    def validar_policia(self):
        """Busca y valida un policia por su CIP"""
        if not self.__policias:
            print("\nNo hay policias registrados.")
            return
        
        cip = input("\nIngrese el CIP del policia: ").strip().upper()
        
        # Buscar policia por CIP
        policia_encontrado = None
        for policia in self.__policias:
            if policia.get_id_policia().upper() == cip:
                policia_encontrado = policia
                break
        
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
