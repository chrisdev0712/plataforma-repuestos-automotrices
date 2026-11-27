"""
Modelos de datos para la plataforma de cotización inversa de repuestos automotrices.
"""

from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Optional


@dataclass
class SolicitudRepuesto:
    id_solicitud: str
    usuario_id: str
    vehiculo_marca: str
    vehiculo_modelo: str
    vehiculo_anio: int
    descripcion_pieza: str
    vin: Optional[str] = None
    foto_referencia_url: Optional[str] = None
    fecha_creacion: datetime = field(default_factory=datetime.now)
    estado: str = "ABIERTA"  # ABIERTA, COTIZADA, CERRADA


@dataclass
class OfertaCotizacion:
    id_oferta: str
    id_solicitud: str
    tienda_id: str
    tienda_nombre: str
    precio_bob: float
    tiempo_entrega_hrs: int
    estado_repuesto: str  # NUEVO_ORIGINAL, ALTERNATIVO, USADO_GARANTIZADO
    disponibilidad_inmediata: bool = True
    fecha_oferta: datetime = field(default_factory=datetime.now)
