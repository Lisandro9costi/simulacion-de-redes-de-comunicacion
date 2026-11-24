import os
import time
import random
os.system("cls")

class Nodo:
    def __init__(self, nombre, capacidad_buffer=3):
        self.nombre = nombre
        self.conexiones = []
        self.buffer = []
        self.capacidad_buffer = capacidad_buffer

    def agregar_conexion(self, nodo):
        self.conexiones.append(nodo)
    
    def eliminar_conexion(self, nodo):
        self.conexiones.remove(nodo)
        time.sleep(3)
        print(f"Comunicación perdida y reconexión dinámica de {nodo.nombre}")
        time.sleep(3)
        print(f"Hola de nuevo {self.nombre}")

    def enviar_mensaje(self, mensaje):
        print(f"{self.nombre} envía: '{mensaje}'")
        for nodo in self.conexiones:
            if random.random() < 0.3:
                print(f"Paquete perdido en el camino hacia {nodo.nombre}")
            else:
                nodo.recibir_mensaje(mensaje, self.nombre)

    def recibir_mensaje(self, mensaje, emisor):
        if len(self.buffer) >= self.capacidad_buffer:
            print(f"Congestión: el buffer de {self.nombre} está lleno, se descartó '{mensaje}'")
        else:
            self.buffer.append((mensaje, emisor))
            print(f"{self.nombre} recibió de {emisor}: '{mensaje}' (buffer: {len(self.buffer)}/{self.capacidad_buffer})")

    def procesar_buffer(self):
        print(f"\n{self.nombre} procesa su buffer:")
        while len(self.buffer) > 0:
            mensaje, emisor = self.buffer.pop(0)
            print(f"{self.nombre} procesó '{mensaje}' de {emisor}")
        print(f"Buffer de {self.nombre} vacío")


servidor = Nodo("Servidor")
cliente1 = Nodo("Cliente 1")
cliente2 = Nodo("Cliente 2")
cliente3 = Nodo("Cliente 3")

servidor.agregar_conexion(cliente1)
servidor.agregar_conexion(cliente2)
servidor.agregar_conexion(cliente3)

servidor.enviar_mensaje("Hola clientes, este es el servidor.")
servidor.enviar_mensaje("Mensaje 2")
servidor.enviar_mensaje("Mensaje 3")
servidor.enviar_mensaje("Mensaje 4")

cliente1.procesar_buffer()
cliente2.procesar_buffer()
cliente3.procesar_buffer()

servidor.eliminar_conexion(cliente1)