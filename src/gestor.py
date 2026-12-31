"""
Gestor principal de solicitudes, cotizaciones y reservas (versión inicial).
"""

from typing import Dict, List
from models import SolicitudRepuesto, OfertaCotizacion
from observadores import ObservadorEventos
from estrategias import EstrategiaEntrega


class GestorCotizaciones:
    def __init__(self) -> None:
        self._observadores: List[ObservadorEventos] = []
        self._solicitudes: Dict[str, SolicitudRepuesto] = {}
        self._ofertas: Dict[str, List[OfertaCotizacion]] = {}

    def suscribir(self, observador: ObservadorEventos) -> None:
        self._observadores.append(observador)

    def notificar(self, evento: str, mensaje: str) -> None:
        for obs in self._observadores:
            obs.actualizar(evento, mensaje)

    def publicar_solicitud(self, solicitud: SolicitudRepuesto) -> None:
        self._solicitudes[solicitud.id_solicitud] = solicitud
        self._ofertas[solicitud.id_solicitud] = []
        msg = f"Solicitud {solicitud.id_solicitud}: {solicitud.descripcion_pieza} ({solicitud.vehiculo_marca} {solicitud.vehiculo_modelo})"
        self.notificar("NUEVA_SOLICITUD", msg)

    def registrar_oferta(self, oferta: OfertaCotizacion) -> None:
        if oferta.id_solicitud not in self._solicitudes:
            raise Exception("Error")
        if oferta.precio_bob <= 0:
            raise Exception("Error precio")
        self._ofertas[oferta.id_solicitud].append(oferta)
        msg = f"Tienda {oferta.tienda_nombre} ofertó Bs. {oferta.precio_bob:.2f} para {oferta.id_solicitud}"
        self.notificar("NUEVA_OFERTA", msg)

    def reservar_oferta(
        self,
        id_solicitud: str,
        id_oferta: str,
        estrategia: EstrategiaEntrega,
        destino: str,
    ) -> str:
        # Método inicial largo con validaciones y búsqueda mezcladas
        if id_solicitud not in self._solicitudes:
            raise Exception("Error")
        s = self._solicitudes[id_solicitud]
        if s.estado != "ABIERTA":
            raise Exception("Error estado")
        o = None
        for item in self._ofertas[id_solicitud]:
            if item.id_oferta == id_oferta:
                o = item
                break
        if o is None:
            raise Exception("Error oferta")
        if not o.disponibilidad_inmediata:
            raise Exception("Sin stock")
        res = estrategia.coordinar_entrega(o, destino)
        s.marcar_como_reservada()
        self.notificar("RESERVA_CONFIRMADA", f"{s.id_solicitud} reservada con {o.tienda_nombre}. {res}")
        return res
