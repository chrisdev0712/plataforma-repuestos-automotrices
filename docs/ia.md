## REGISTRO DE USO DE IA

### Herramientas utilizadas

- ChatGPT y Gemini (para apoyo en el diseno de diagramas PlantUML, revision de patrones y estructura de documentacion).
- Visual Studio Code con Copilot Chat (para generar la primera version del codigo en Python, detectar olores y refactorizar dentro del editor).
- PlantUML web (https://www.plantuml.com/) para renderizar y exportar los archivos `.puml` a `.png` sin incluir datos sensibles.

### Que pedi a las herramientas de IA

- Generar el codigo PlantUML para el diagrama de clases (`docs/clases.puml`) y el diagrama de secuencia (`docs/secuencia.puml`) de mi proyecto de cotizacion inversa y reserva de repuestos automotrices.
- Crear una primera version en Python dentro de `src/` implementando las clases del diagrama con los patrones Observer y Strategy.
- Revisar la primera version del codigo para identificar al menos tres olores de codigo y proponer refactorizaciones concretas.
- Ayudarme a organizar la tabla de justificacion de patrones (`docs/justificacion.md`) y verificar que los archivos del repositorio cumplan con la estructura pedida.

### Que revise y corregi del resultado

- Alcance del proyecto: en las primeras respuestas la IA incluia modulos de pagos en linea y pasarelas; lo corregi porque mi proyecto solo contempla consulta de disponibilidad, cotizacion, reserva y logistica de entrega (retiro en tienda o envio contra entrega).
- Coherencia entre diagramas y codigo: revise que todas las clases y metodos de `docs/clases.puml` (`SolicitudRepuesto`, `OfertaCotizacion`, `ObservadorEventos`, `NotificadorTienda`, `EstrategiaEntrega`, `RetiroEnTienda`, `EnvioADomicilio` y `GestorCotizaciones`) existan exactamente igual en `src/` y que el flujo de `docs/secuencia.puml` coincida con `src/main.py`.
- Convenciones de nomenclatura: ajuste los nombres en el codigo y en `docs/glosario.md` para respetar las convenciones de Python (`PascalCase` para clases, `snake_case` para funciones/variables y `UPPER_SNAKE_CASE` para constantes), ya que inicialmente habia puesto `camelCase`.
- Refactorizacion y pruebas: de la primera version generada (commit `cdfa7da`) se corrigieron tres olores concretos en el commit `322a08f` (cadenas/numeros magicos, metodo largo `reservar_oferta` y excepciones genericas con variables abreviadas) y verifique manualmente la ejecucion con `python src/main.py`.
- Redaccion propia: en `docs/glosario.md` y `docs/recurso.md` mantuve mis propias definiciones y comentarios de los videos de apoyo, contrastandolos con lo visto en la unidad.
