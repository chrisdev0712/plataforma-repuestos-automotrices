"""
Módulo principal: demostración ejecutable del componente de cotización y reserva.
"""

from models import OfertaCotizacion, SolicitudRepuesto
from observadores import NotificadorTienda
from estrategias import COSTO_BASE_ENVIO_BOB, EnvioADomicilio, RetiroEnTienda
from gestor import GestorCotizaciones


def ejecutar_demostracion() -> None:
    print("=" * 65)
    print("PLATAFORMA DE COTIZACIÓN INVERSA Y RESERVA DE REPUESTOS")
    print("=" * 65)

    gestor = GestorCotizaciones()
    gestor.suscribir(NotificadorTienda("Importadora Tokio Motors"))
    gestor.suscribir(NotificadorTienda("Repuestos Automotrices El Sol"))

    solicitud_embrague = SolicitudRepuesto(
        id_solicitud="SOL-2026-001",
        usuario_id="USR-MEC-88",
        vehiculo_marca="Toyota",
        vehiculo_modelo="Hilux",
        vehiculo_anio=2021,
        descripcion_pieza="Bomba de embrague principal",
        vin="8AJBA3CD0E1234567",
    )

    print("\n1) Publicando solicitud del cliente:")
    gestor.publicar_solicitud(solicitud_embrague)

    oferta_tokio = OfertaCotizacion(
        id_oferta="OFR-101",
        id_solicitud=solicitud_embrague.id_solicitud,
        tienda_id="TND-CENTRO",
        tienda_nombre="Importadora Tokio Motors",
        precio_bob=380.00,
        tiempo_entrega_hrs=2,
        estado_repuesto="NUEVO_ORIGINAL",
    )
    oferta_el_sol = OfertaCotizacion(
        id_oferta="OFR-102",
        id_solicitud=solicitud_embrague.id_solicitud,
        tienda_id="TND-NORTE",
        tienda_nombre="Repuestos Automotrices El Sol",
        precio_bob=240.00,
        tiempo_entrega_hrs=1,
        estado_repuesto="ALTERNATIVO_JAPONES",
    )

    print("\n2) Tiendas registrando cotizaciones:")
    gestor.registrar_oferta(oferta_tokio)
    gestor.registrar_oferta(oferta_el_sol)

    print("\n3) Cliente reservando oferta con estrategia Envío a Domicilio:")
    resumen_delivery = gestor.reservar_oferta(
        id_solicitud=solicitud_embrague.id_solicitud,
        id_oferta=oferta_el_sol.id_oferta,
        estrategia=EnvioADomicilio(costo_envio_bob=COSTO_BASE_ENVIO_BOB),
        destino="Av. Blanco Galindo Km 5, Cochabamba",
    )
    print(f"    Resultado: {resumen_delivery}")

    print("\n4) Demostración de intercambio de estrategia (Retiro en Tienda):")
    solicitud_frenos = SolicitudRepuesto(
        id_solicitud="SOL-2026-002",
        usuario_id="USR-CLI-12",
        vehiculo_marca="Nissan",
        vehiculo_modelo="Sentra",
        vehiculo_anio=2018,
        descripcion_pieza="Pastillas de freno delanteras",
    )
    gestor.publicar_solicitud(solicitud_frenos)
    gestor.registrar_oferta(
        OfertaCotizacion(
            id_oferta="OFR-201",
            id_solicitud=solicitud_frenos.id_solicitud,
            tienda_id="TND-CENTRO",
            tienda_nombre="Importadora Tokio Motors",
            precio_bob=190.00,
            tiempo_entrega_hrs=1,
            estado_repuesto="NUEVO_ORIGINAL",
        )
    )
    resumen_retiro = gestor.reservar_oferta(
        id_solicitud=solicitud_frenos.id_solicitud,
        id_oferta="OFR-201",
        estrategia=RetiroEnTienda(),
        destino="Sucursal Centro - Av. Heroínas",
    )
    print(f"    Resultado: {resumen_retiro}")
    print("=" * 65)


if __name__ == "__main__":
    ejecutar_demostracion()
