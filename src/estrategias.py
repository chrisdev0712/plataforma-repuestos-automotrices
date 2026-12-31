"""
Patrón Strategy: estrategias intercambiables de coordinación de entrega.
Permite agregar nuevas modalidades (p. ej. envío express) sin modificar GestorCotizaciones.
"""

from abc import ABC, abstractmethod
from models import OfertaCotizacion

COSTO_BASE_ENVIO_BOB = 25.0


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
    def __init__(self, costo_envio_bob: float = COSTO_BASE_ENVIO_BOB) -> None:
        if costo_envio_bob < 0:
            raise ValueError("El costo de envío no puede ser negativo.")
        self.costo_envio_bob = costo_envio_bob

    def coordinar_entrega(self, oferta: OfertaCotizacion, destino: str) -> str:
        total_contra_entrega = oferta.precio_bob + self.costo_envio_bob
        return (
            f"Envío a domicilio hacia '{destino}' desde '{oferta.tienda_nombre}'. "
            f"Repuesto: Bs. {oferta.precio_bob:.2f} + Envío: Bs. {self.costo_envio_bob:.2f} "
            f"= Total contra entrega: Bs. {total_contra_entrega:.2f}."
        )
