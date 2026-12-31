# Revisión de Olores de Código y Refactorizaciones

A continuación se documentan tres olores de código detectados en la primera versión del componente (commit `cdfa7da`) y las refactorizaciones aplicadas en el commit **`322a08f`**.

---

## Olor 1: Cadenas y números mágicos (*Magic Strings / Magic Numbers*)
- **Ubicación:** `src/models.py`, `src/estrategias.py`, `src/gestor.py`.
- **Problema:** Los estados (`"ABIERTA"`, `"RESERVADA"`), nombres de eventos (`"NUEVA_SOLICITUD"`, `"NUEVA_OFERTA"`, `"RESERVA_CONFIRMADA"`) y el costo base de envío (`25.0`) estaban escritos como literales dispersos, facilitando errores tipográficos silenciosos y dificultando cambios globales.
- **Refactorización aplicada:** Extracción a constantes explícitas en `UPPER_SNAKE_CASE` (`ESTADO_ABIERTA`, `ESTADO_RESERVADA`, `COSTO_BASE_ENVIO_BOB`, `EVENTO_NUEVA_SOLICITUD`, `EVENTO_NUEVA_OFERTA`, `EVENTO_RESERVA_CONFIRMADA`).
- **Commit:** `322a08f`

**Antes (`cdfa7da`):**
```python
if s.estado != "ABIERTA":
    raise Exception("Error estado")
...
self.notificar("RESERVA_CONFIRMADA", ...)
```

**Después (`322a08f`):**
```python
if solicitud.estado != ESTADO_ABIERTA:
    raise ValueError(
        f"La solicitud '{id_solicitud}' tiene estado '{solicitud.estado}' y no admite nuevas acciones."
    )
...
self.notificar(EVENTO_RESERVA_CONFIRMADA, ...)
```

- **Por qué mejora la lectura:** El significado de cada valor queda explícito en un único punto de verdad; quien lee el código identifica de inmediato que se trata de reglas de negocio constantes y no de texto arbitrario.

---

## Olor 2: Método largo con múltiples responsabilidades (*Long Method*)
- **Ubicación:** `src/gestor.py` (`GestorCotizaciones.reservar_oferta`).
- **Problema:** En la primera versión, `reservar_oferta()` mezclaba en un mismo bloque la validación de existencia de la solicitud, la verificación de estado, la búsqueda manual de la oferta en la lista, la comprobación de stock, la delegación a la estrategia y la notificación.
- **Refactorización aplicada:** *Extract Method* — se extrajeron los métodos privados `_obtener_solicitud_abierta()` (reutilizado también en `registrar_oferta()`) y `_buscar_oferta_disponible()`.
- **Commit:** `322a08f`

**Antes (`cdfa7da`):**
```python
def reservar_oferta(self, id_solicitud, id_oferta, estrategia, destino) -> str:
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
```

**Después (`322a08f`):**
```python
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
```

- **Por qué mejora la lectura:** `reservar_oferta()` ahora se lee de arriba hacia abajo como una secuencia clara de 5 pasos de negocio, sin ruido de bucles ni validaciones anidadas, y elimina duplicación al reutilizar `_obtener_solicitud_abierta()`.

---

## Olor 3: Manejo genérico de errores y nombres poco expresivos
- **Ubicación:** `src/gestor.py` y `src/main.py`.
- **Problema:** Se lanzaban excepciones genéricas (`Exception("Error")`, `Exception("Error precio")`) que no indican la causa real ni el tipo de fallo, y se utilizaban identificadores abreviados (`s`, `o`, `res`, `o1`, `o2`, `r`, `s2`, `r2`) que dificultan seguir el flujo sin releer líneas anteriores.
- **Refactorización aplicada:** Reemplazo por `ValueError` con mensajes contextuales (incluyendo IDs y motivo exacto) y renombrado a identificadores que revelan la intención (`solicitud_embrague`, `oferta_tokio`, `oferta_el_sol`, `detalle_entrega`, `resumen_delivery`, `resumen_retiro`).
- **Commit:** `322a08f`

**Antes (`cdfa7da`):**
```python
if oferta.id_solicitud not in self._solicitudes:
    raise Exception("Error")
if oferta.precio_bob <= 0:
    raise Exception("Error precio")
...
o1 = OfertaCotizacion(...)
r = gestor.reservar_oferta(...)
```

**Después (`322a08f`):**
```python
self._obtener_solicitud_abierta(oferta.id_solicitud)
if oferta.precio_bob <= 0:
    raise ValueError("El precio de la oferta debe ser mayor a cero.")
...
oferta_tokio = OfertaCotizacion(...)
resumen_delivery = gestor.reservar_oferta(...)
```

- **Por qué mejora la lectura:** Los nombres descriptivos comunican qué representa cada objeto en el dominio de repuestos sin necesidad de comentarios extra, y las excepciones específicas permiten diagnosticar errores al instante.
