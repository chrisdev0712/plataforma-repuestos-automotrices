## RECURSO COMPLEMENTARIO (Videos de @jhondotdev)

### Video 1: Principio YAGNI

- Enlace: https://www.tiktok.com/@jhondotdev/video/7709152039602982151
- Que explica: El principio YAGNI que significa no construyas algo que no necesitas. Quiere decir que hagas para el presente las cosas que necesites y no intentes adelantarte a construir para el futuro porque puede que ni lo uses ni lo necesites.
- Idea util que me llevo: Desarrollar para el presente (como un MVP simple de repuestos sin pagos en linea) y para el futuro segun se vaya necesitando recien construirlo.
- Matiz o duda frente a las lecturas: En el video dice de no adelantarse nada, pero revisando las lecturas sobre el principio abierto/cerrado hay que tener cuidado de no cerrar demasiado el diseno; no hay que programar cosas que no se usan, pero si dejar interfaces limpias para poder extender despues sin romper lo que ya funciona.

### Video 2: Principio DRY

- Enlace: https://www.tiktok.com/@jhondotdev/video/7709151893452311816
- Que explica: Principio DRY significa que no repitas codigo en varios lugares, es mejor hacer una funcion o modulo que resuelva esa situacion y cuando necesites modificar no tendras que buscar todos los lugares donde esta el codigo sino solo modificaras la funcion o modulo que creaste para dar con la solucion.
- Idea util que me llevo: Centralizar las validaciones que se repiten (por ejemplo revisar si una solicitud sigue abierta) en un solo metodo para no copiar y pegar la misma logica.
- Matiz o duda frente a las lecturas: Contra lo que vimos de cohesion y acoplamiento en la unidad, verificaria hasta que punto conviene juntar codigo parecido, porque si mezclas dos procesos que hoy se parecen pero cambian por motivos distintos terminas generando acoplamiento innecesario.

### Video 3: Principio KISS

- Enlace: https://www.tiktok.com/@jhondotdev/video/7709151708923874567
- Que explica: El principio de KISS significa que desarrolles codigo siempre lo mas simple y entendible para que puedas leerlo tu mismo u otras personas. Y la regla menciona que trates de ir siempre por la forma mas facil y solo hacerla mas compleja en caso de necesidad.
- Idea util que me llevo: Mantener funciones pequenas y claras en el proyecto y no meter patrones de diseno por obligacion si no resuelven un problema real.
- Matiz o duda frente a las lecturas: Comparando con las lecturas de patrones de diseno, mantenerlo simple no siempre significa meter todo en una sola clase; a veces usar un patron como Strategy simplifica el codigo porque evita llenar todo de if/elif largos y dificiles de leer.
