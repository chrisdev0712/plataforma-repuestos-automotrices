"""
Patrón Observer: notificaciones en tiempo real hacia las tiendas registradas.
"""

from abc import ABC, abstractmethod


class ObservadorEventos(ABC):
    @abstractmethod
    def actualizar(self, evento: str, mensaje: str) -> None:
        pass


class NotificadorTienda(ObservadorEventos):
    def __init__(self, tienda_nombre: str) -> None:
        self.tienda_nombre = tienda_nombre

    def actualizar(self, evento: str, mensaje: str) -> None:
        print(f"    [Notificación -> {self.tienda_nombre}] ({evento}): {mensaje}")
