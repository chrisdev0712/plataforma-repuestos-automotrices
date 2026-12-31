"""
Patrón Strategy: estrategias intercambiables de coordinación de entrega.
"""

from abc import ABC, abstractmethod
from models import OfertaCotizacion


class EstrategiaEntrega(ABC):
    @abstractmethod
    def coordinar_entrega(self, oferta: OfertaCotizacion, destino: str) -> str:
        pass


class RetiroEnTienda(EstrategiaEntrega):
    def coordinar_entrega(self, oferta: OfertaCotizacion, destino: str) -> str:
        return (
            f"Retiro presencial en '{oferta.tienda_nombre}' ({destino}). "
            f"Total a pagar en tienda: Bs. {oferta.precio_bob:.2f}. "
            f"Tiempo estimado de alistado: {oferta.tiempo_entrega_hrs}h."
        )


class EnvioADomicilio(EstrategiaEntrega):
    def __init__(self, costo_envio_bob: float = 25.0) -> None:
        self.costo_envio_bob = costo_envio_bob

    def coordinar_entrega(self, oferta: OfertaCotizacion, destino: str) -> str:
        total = oferta.precio_bob + self.costo_envio_bob
        return (
            f"Envío a domicilio hacia '{destino}' desde '{oferta.tienda_nombre}'. "
            f"Repuesto: Bs. {oferta.precio_bob:.2f} + Envío: Bs. {self.costo_envio_bob:.2f} "
            f"= Total contra entrega: Bs. {total:.2f}."
        )
