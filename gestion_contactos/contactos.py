class Contacto: # Clase que representa un contacto individual
   
    def __init__(self, nombre, telefono, correo, direccion):# Paso 1: Encapsulacion, para iniciar los atributos del contacto.
        self.__nombre = nombre
        self.__telefono = telefono
        self.__correo = correo
        self.__direccion = direccion

    def get_nombre(self):# Usamos el método getter que nos permite acceder a los datos del contacto.
        return self.__nombre

    def get_telefono(self):
        return self.__telefono

    def get_correo(self):
        return self.__correo

    def get_direccion(self):
        return self.__direccion

    def set_telefono(self, telefono): # Usamos el método setter, que nos permite modificar los datos del contacto.
        self.__telefono = telefono

    def set_correo(self, correo):
        self.__correo = correo

    def set_direccion(self, direccion):
        self.__direccion = direccion

    def to_dict(self):# Convierte la información del contacto a un diccionario
        return {
            "nombre": self.__nombre,
            "telefono": self.__telefono,
            "correo": self.__correo,
            "direccion": self.__direccion
        }
class AgendaContactos: # Clase que gestiona la lista de contactos
    def __init__(self):# Paso 2: Iniciar la lista de contactos
        self.contactos = []

    def agregar_contacto(self, contacto):# Paso 3: Agregar un nuevo contacto
        self.contactos.append(contacto)

    def buscar_por_nombre(self, nombre):# Paso 4: Buscar un contacto por nombre
        for contacto in self.contactos:
            if contacto.get_nombre().lower() == nombre.lower():
                return contacto
        return None

    def buscar_por_telefono(self, telefono):# Paso 5: Buscar un contacto por teléfono
        for contacto in self.contactos:
            if contacto.get_telefono() == telefono:
                return contacto
        return None

    def editar_contacto(self, nombre, nuevo_telefono, nuevo_correo, nueva_direccion):# Paso 6: Editar los datos de un contacto existente
        contacto = self.buscar_por_nombre(nombre)
        if contacto:
            contacto.set_telefono(nuevo_telefono)
            contacto.set_correo(nuevo_correo)
            contacto.set_direccion(nueva_direccion)
            return True
        return False

    def eliminar_contacto(self, nombre):# Paso 7: Eliminar un contacto
        contacto = self.buscar_por_nombre(nombre)
        if contacto:
            self.contactos.remove(contacto)
            return True
        return False

    def listar_contactos(self):# Paso 8: Obtener la lista completa de contactos
        return [contacto.to_dict() for contacto in self.contactos]

def menu(): # Paso 9: Crear la agenda de contactos
    agenda = AgendaContactos()

    while True:# Paso 10: Mostrar menú principal
        print("\n--- Sistema de Gestión de Contactos ---")
        print("1. Agregar contacto")
        print("2. Buscar contacto")
        print("3. Editar contacto")
        print("4. Eliminar contacto")
        print("5. Listar contactos")
        print("6. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":# Agregar contacto
            nombre = input("Nombre: ")
            telefono = input("Teléfono: ")
            correo = input("Correo: ")
            direccion = input("Dirección: ")

            contacto = Contacto(nombre, telefono, correo, direccion)
            agenda.agregar_contacto(contacto)
            print("Contacto agregado correctamente.")

        elif opcion == "2":# Buscar contacto
            nombre = input("Nombre a buscar: ")
            contacto = agenda.buscar_por_nombre(nombre)
            if contacto:
                print(contacto.to_dict())
            else:
                print("Contacto no encontrado.")

        elif opcion == "3":# Editar contacto
            nombre = input("Nombre del contacto a editar: ")
            contacto = agenda.buscar_por_nombre(nombre)

            if contacto:
                nuevo_telefono = input("Nuevo teléfono: ")
                nuevo_correo = input("Nuevo correo: ")
                nueva_direccion = input("Nueva dirección: ")

                agenda.editar_contacto(
                    nombre,
                    nuevo_telefono,
                    nuevo_correo,
                    nueva_direccion
                )
                print("Contacto editado correctamente.")
            else:
                print("Contacto no encontrado.")

        elif opcion == "4":# Eliminar contacto
            nombre = input("Nombre a eliminar: ")
            if agenda.eliminar_contacto(nombre):
                print("Contacto eliminado.")
            else:
                print("Contacto no encontrado.")

        elif opcion == "5":# Listar contactos
            for c in agenda.listar_contactos():
                print(c)

        elif opcion == "6": # Salir
            break

        else:
            print("Opción inválida")

    print("Saliendo del sistema de gestión de contactos.")

if __name__ == "__main__":# Punto de entrada del programa
    menu()