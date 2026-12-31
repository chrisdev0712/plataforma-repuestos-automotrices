# Plataforma Digital de Cotización Inversa y Reserva de Repuestos Automotrices

## 1. Problema y Afectados
La dispersión y falta de digitalización en el mercado de repuestos automotrices obliga a conductores y mecánicos a desplazarse físicamente de tienda en tienda para consultar disponibilidad y comparar precios, perdiendo horas valiosas. Afecta a propietarios de vehículos inmovilizados por fallas mecánicas y a pequeños comercios de autopartes que pierden ventas al no contar con canales digitales para visibilizar su inventario en tiempo real.

## 2. Modelo de Proceso y Metodología de Desarrollo
Se propone un **modelo de proceso iterativo e incremental** bajo la metodología ágil **Scrum**. Se justifica por dos criterios:

1. **Despliegue progresivo de valor (MVP):** Permite lanzar rápidamente una versión base centrada en publicar la solicitud, recibir ofertas y reservar la pieza (sin pagos en línea), validando la interacción comercial antes de incorporar módulos más complejos.
2. **Adaptabilidad continua a los usuarios:** Facilita ajustar la usabilidad del sistema mediante sprints cortos basados en la retroalimentación directa de dueños de tiendas poco familiarizados con la tecnología.

## 3. Estructura del Repositorio
```text
plataforma-repuestos-automotrices/
├── src/
│   ├── models.py          # Entidades SolicitudRepuesto y OfertaCotizacion
│   ├── observadores.py    # Patrón Observer (ObservadorEventos, NotificadorTienda)
│   ├── estrategias.py     # Patrón Strategy (EstrategiaEntrega, RetiroEnTienda, EnvioADomicilio)
│   ├── gestor.py          # GestorCotizaciones (coordinador de solicitudes, ofertas y reservas)
│   └── main.py            # Demostración ejecutable del componente
├── docs/
│   ├── glosario.md        # Glosario de diseño en palabras propias
│   ├── recurso.md         # Comentarios y contraste de videos complementarios
│   ├── clases.puml        # Diagrama de clases (PlantUML)
│   ├── clases.png         # Imagen exportada del diagrama de clases
│   ├── secuencia.puml     # Diagrama de secuencia (PlantUML)
│   ├── secuencia.png      # Imagen exportada del diagrama de secuencia
│   ├── justificacion.md   # Tabla de justificación de patrones
│   ├── olores.md          # Revisión de olores de código y refactorizaciones
│   └── ia.md              # Registro de uso responsable de IA
├── .gitignore
└── README.md
```

## 4. Cómo Ejecutar el Componente
Requisitos: **Python 3.10 o superior** (no requiere librerías externas).

Desde la raíz del repositorio, ejecuta:

```bash
python src/main.py
```

La demostración publica una solicitud de repuesto, notifica a las tiendas suscritas (**Observer**), registra cotizaciones y reserva ofertas intercambiando estrategias de entrega (`EnvioADomicilio` y `RetiroEnTienda`, patrón **Strategy**).
