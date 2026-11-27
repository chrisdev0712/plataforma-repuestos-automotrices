"""
Módulo principal: Flujo de prueba de cotización inversa y recepción de ofertas.
"""

from models import SolicitudRepuesto, OfertaCotizacion


def ejecutar_demostracion():
    print("=" * 60)
    print("SISTEMA DE COTIZACIÓN INVERSA - REPUESTOS AUTOMOTRICES")
    print("=" * 60)

    # 1. Simulación de comprador publicando requerimiento
    solicitud = SolicitudRepuesto(
        id_solicitud="SOL-2026-001",
        usuario_id="USR-MEC-88",
        vehiculo_marca="Toyota",
        vehiculo_modelo="Hilux",
        vehiculo_anio=2021,
        descripcion_pieza="Bomba de embrague principal",
        vin="8AJBA3CD0E1234567",
        foto_referencia_url="https://storage.plataforma.com/uploads/bomba_embrague_sample.jpg"
    )

    print(f"\n[+] Solicitud creada con éxito:")
    print(f"    ID: {solicitud.id_solicitud}")
    print(f"    Vehículo: {solicitud.vehiculo_marca} {solicitud.vehiculo_modelo} ({solicitud.vehiculo_anio})")
    print(f"    Pieza solicitada: {solicitud.descripcion_pieza}")
    print(f"    VIN detectado: {solicitud.vin}")
    print(f"    Estado actual: {solicitud.estado}")

    # 2. Simulación de tiendas respondiendo en tiempo real
    ofertas = [
        OfertaCotizacion(
            id_oferta="OFR-101",
            id_solicitud=solicitud.id_solicitud,
            tienda_id="TND-CENTRO",
            tienda_nombre="Importadora Tokio Motors",
            precio_bob=380.00,
            tiempo_entrega_hrs=2,
            estado_repuesto="NUEVO_ORIGINAL",
            disponibilidad_inmediata=True
        ),
        OfertaCotizacion(
            id_oferta="OFR-102",
            id_solicitud=solicitud.id_solicitud,
            tienda_id="TND-NORTE",
            tienda_nombre="Repuestos Automotrices El Sol",
            precio_bob=240.00,
            tiempo_entrega_hrs=1,
            estado_repuesto="ALTERNATIVO_JAPONES",
            disponibilidad_inmediata=True
        )
    ]

    print(f"\n[+] Cotizaciones recibidas de proveedores locales ({len(ofertas)} ofertas):")
    for o in ofertas:
        print(f"    - Tienda: {o.tienda_nombre} | Precio: Bs. {o.precio_bob:.2f} | Tipo: {o.estado_repuesto} | Entrega: {o.tiempo_entrega_hrs}h")

    print("\n[✓] Flujo de cotización inversa completado satisfactoriamente.")
    print("=" * 60)


if __name__ == "__main__":
    ejecutar_demostracion()
