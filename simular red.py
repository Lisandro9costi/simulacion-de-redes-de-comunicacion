import os
import time
os.system("cls")

class Nodo:
    def __init__(self, nombre):
        self.nombre = nombre
        self.conexiones = []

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
            nodo.recibir_mensaje(mensaje, self.nombre)

    def recibir_mensaje(self, mensaje, emisor):
        print(f"{self.nombre} recibió de {emisor}: '{mensaje}'")


servidor = Nodo("Servidor")
cliente1 = Nodo("Cliente 1")
cliente2 = Nodo("Cliente 2")
cliente3 = Nodo("Cliente 3")

servidor.agregar_conexion(cliente1)
servidor.agregar_conexion(cliente2)
servidor.agregar_conexion(cliente3)

servidor.enviar_mensaje("Hola clientes, este es el servidor.")

servidor.eliminar_conexion(cliente1)
