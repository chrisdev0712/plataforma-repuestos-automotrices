"""
Gestor principal de solicitudes, cotizaciones y reservas.
Aplica los patrones Observer (notificaciones) y Strategy (coordinación de entrega).
"""

from typing import Dict, List
from models import ESTADO_ABIERTA, OfertaCotizacion, SolicitudRepuesto
from observadores import ObservadorEventos
from estrategias import EstrategiaEntrega

EVENTO_NUEVA_SOLICITUD = "NUEVA_SOLICITUD"
EVENTO_NUEVA_OFERTA = "NUEVA_OFERTA"
EVENTO_RESERVA_CONFIRMADA = "RESERVA_CONFIRMADA"


class GestorCotizaciones:
    def __init__(self) -> None:
        self._observadores: List[ObservadorEventos] = []
        self._solicitudes: Dict[str, SolicitudRepuesto] = {}
        self._ofertas: Dict[str, List[OfertaCotizacion]] = {}

    def suscribir(self, observador: ObservadorEventos) -> None:
        self._observadores.append(observador)

    def notificar(self, evento: str, mensaje: str) -> None:
        for observador in self._observadores:
            observador.actualizar(evento, mensaje)

    def publicar_solicitud(self, solicitud: SolicitudRepuesto) -> None:
        if solicitud.id_solicitud in self._solicitudes:
            raise ValueError(f"Ya existe una solicitud registrada con ID '{solicitud.id_solicitud}'.")
        self._solicitudes[solicitud.id_solicitud] = solicitud
        self._ofertas[solicitud.id_solicitud] = []
        mensaje = (
            f"Solicitud {solicitud.id_solicitud}: {solicitud.descripcion_pieza} "
            f"({solicitud.vehiculo_marca} {solicitud.vehiculo_modelo})"
        )
        self.notificar(EVENTO_NUEVA_SOLICITUD, mensaje)

    def registrar_oferta(self, oferta: OfertaCotizacion) -> None:
        self._obtener_solicitud_abierta(oferta.id_solicitud)
        if oferta.precio_bob <= 0:
            raise ValueError("El precio de la oferta debe ser mayor a cero.")
        self._ofertas[oferta.id_solicitud].append(oferta)
        mensaje = (
            f"Tienda {oferta.tienda_nombre} ofertó Bs. {oferta.precio_bob:.2f} "
            f"para la solicitud {oferta.id_solicitud}"
        )
        self.notificar(EVENTO_NUEVA_OFERTA, mensaje)

    def reservar_oferta(
        self,
        id_solicitud: str,
        id_oferta: str,
        estrategia: EstrategiaEntrega,
        destino: str,
    ) -> str:
        solicitud = self._obtener_solicitud_abierta(id_solicitud)
        oferta = self._buscar_oferta_disponible(id_solicitud, id_oferta)
        detalle_entrega = estrategia.coordinar_entrega(oferta, destino)
        solicitud.marcar_como_reservada()
        self.notificar(
            EVENTO_RESERVA_CONFIRMADA,
            f"{solicitud.id_solicitud} reservada con {oferta.tienda_nombre}. {detalle_entrega}",
        )
        return detalle_entrega

    def _obtener_solicitud_abierta(self, id_solicitud: str) -> SolicitudRepuesto:
        solicitud = self._solicitudes.get(id_solicitud)
        if solicitud is None:
            raise ValueError(f"No se encontró la solicitud '{id_solicitud}'.")
        if solicitud.estado != ESTADO_ABIERTA:
            raise ValueError(
                f"La solicitud '{id_solicitud}' tiene estado '{solicitud.estado}' y no admite nuevas acciones."
            )
        return solicitud

    def _buscar_oferta_disponible(self, id_solicitud: str, id_oferta: str) -> OfertaCotizacion:
        for oferta in self._ofertas[id_solicitud]:
            if oferta.id_oferta == id_oferta:
                if not oferta.disponibilidad_inmediata:
                    raise ValueError(f"La oferta '{id_oferta}' no cuenta con stock disponible.")
                return oferta
        raise ValueError(f"No se encontró la oferta '{id_oferta}' para la solicitud '{id_solicitud}'.")
