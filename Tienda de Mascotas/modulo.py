import datetime

class Producto:
    def __init__(self, id_producto, nombre, categoria, precio, stock):
        self.id_producto = id_producto
        self.nombre = nombre
        self.categoria = categoria  # Alimento, Accesorio, Farmacia
        self.precio = precio
        self.stock = stock
    
    def actualizar_stock(self, cantidad):
        if self.stock + cantidad >= 0:
            self.stock += cantidad
            return True
        return False

def __str__(self):
        return f"[{self.id_producto}] {self.nombre} ({self.categoria}) - ${self.precio} | Stock: {self.stock}"


class Mascota:
    def __init__(self, nombre, especie, raza, edad, dueño):
        self.nombre = nombre
        self.especie = especie
        self.raza = raza
        self.edad = edad
        self.dueño = dueño

    def __str__(self):
        return f"{self.nombre} ({self.especie}/{self.raza}) - Dueño: {self.dueño}"


class Turno:
    def __init__(self, fecha_hora, mascota, servicio):
        self.fecha_hora = fecha_hora  # Objeto datetime
        self.mascota = mascota        # Objeto Mascota
        self.servicio = servicio      # Peluquería, Veterinaria, Guardería

    def __str__(self):
        fecha_str = self.fecha_hora.strftime("%d/%m/%Y %H:%M")
        return f"📅 {fecha_str} | {self.servicio.upper()} -> Mascota: {self.mascota.nombre} ({self.mascota.dueño})"


class TiendaMascotas:
    def __init__(self, nombre):
        self.nombre = nombre
        self.inventario = {}
        self.turnos = []

    # Gestión de Inventario
    def agregar_producto(self, producto):
        self.inventario[producto.id_producto] = producto

    def mostrar_inventario(self):
        print(f"\n--- Inventario de {self.nombre} ---")
        if not self.inventario:
            print("El inventario está vacío.")
        for prod in self.inventario.values():
            print(prod)

    # Gestión de Turnos
    def agendar_turno(self, fecha_hora, mascota, servicio):
        # Evitar duplicados exactos de horario
        for t in self.turnos:
            if t.fecha_hora == fecha_hora:
                print("❌ Error: Ya existe un turno programado para esa fecha y hora.")
                return False
        nuevo_turno = Turno(fecha_hora, mascota, servicio)
        self.turnos.append(nuevo_turno)
        # Ordenar turnos por fecha de forma cronológica
        self.turnos.sort(key=lambda x: x.fecha_hora)
        print(f"✅ Turno agendado con éxito para {mascota.nombre}.")
        return True

    def mostrar_turnos(self):
        print(f"\n--- Agenda de Turnos - {self.nombre} ---")
        if not self.turnos:
            print("No hay turnos programados.")
        for turno in self.turnos:
            print(turno)


def ejecutar_menu():
    mi_tienda=TiendaMascotas("PetShop Cordoba")

    while True:
        print(f"\n===== SISTEMA DE GESTIÓN: {mi_tienda.nombre.upper()} =====")
        print("1. Ver Inventario")
        print("2. Agregar Producto Nuevo")
        print("3. Simular Venta (Descontar Stock)")
        print("4. Programar Reserva (Turno)")
        print("5. Ver Agenda de Turnos")
        print("6. Salir")
        
        opcion = int(input("Seleccione una opción (1-6): "))

        if opcion==1:
            mi_tienda.mostrar_inventario()
        elif opcion==2:
            print("\n--- Registrar nuevo producto----")
            id_producto=input("Id unico (ej:C03)").upper()
            if id_producto in mi_tienda.inventario:
                print("Error. El Id ya existe") 
                continue
            nombre=input("Ingrese el nombre del producto")
            cat=input("Ingrese la categoria del producto(Alimento/Farmacia/Accesorio)")
            try:
                precio=float(input("Precio: "))
                stock=int(input("Stock inicial"))
                mi_tienda.agregar_producto(Producto(id_producto,nombre,cat,precio,stock))
                print(f"Producto agregado con exito!!!")
            except ValueError:
                print("Error.El Precio y el Stock deben ser numericos")
        elif opcion==3:
            mi_tienda.mostrar_inventario()
            id_prod = input("\nIngrese el ID del producto a vender: ").upper()
            if id_prod in mi_tienda.inventario:
                prod = mi_tienda.inventario[id_prod]
                try:
                    cant = int(input(f"Cantidad de '{prod.nombre}' a vender: "))
                    if prod.actualizar_stock(-cant):
                        print(f"✅ Venta procesada. Stock restante: {prod.stock}")
                    else:
                        print("❌ Error: Stock insuficiente.")
                except ValueError:
                    print("❌ Error: Ingrese una cantidad entera válida.")
            else:
                print("❌ Producto no encontrado.")
        elif opcion==4:
            print("\n--- Datos del Cliente y Mascota ---")
            duenio = input("Nombre del dueño: ")
            m_nombre = input("Nombre de la mascota: ")
            especie = input("Especie (Perro, Gato, etc.): ")
            raza = input("Raza: ")
            try:
                edad = int(input("Edad de la mascota: "))
                mascota = Mascota(m_nombre, especie, raza, edad, duenio)
                
                print("\n--- Datos del Turno ---")
                servicio = input("Servicio (Peluquería/Veterinaria/Guardería): ")
                fecha_str = input("Fecha (DD/MM/AAAA): ")
                hora_str = input("Hora (HH:MM): ")
                
                # Procesar y validar la fecha ingresada
                dia, mes, anio = map(int, fecha_str.split('/'))
                hora, minuto = map(int, hora_str.split(':'))
                fecha_hora = datetime.datetime(anio, mes, dia, hora, minuto)
                mi_tienda.agendar_turno(fecha_hora, mascota, servicio)
            except (ValueError, IndexError):
                print("❌ Error en el formato de los datos ingresados. Intente de nuevo.")

        elif opcion ==5:
            mi_tienda.mostrar_turnos()
        elif opcion==6:
            print("Gracias por utilizar nuestro Sistema de Gestion")
            break
        else:
            print("Has ingresado una opcion no valida.Intenta de Nuevo")