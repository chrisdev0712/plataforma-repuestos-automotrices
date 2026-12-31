## PRINCIPIOS

- cohesion: Los elementos de un modulo trabajan para cumplir bien un proposito en comun
- acoplamiento: Es la dependencia que tienen las diferentes clases o modulos (acoplamiento bajo y alto)
- responsabilidad unica: Una sola clase debe tener una unica responsabilidad o motivo principal
- abierto/cerrado: Aqui las clases deben estar abiertas para su extension pero cerradas para su modificacion (osea podemos agregar nuevas funcionalidades siempre y cuando no modifiquemos codigo existente)
- Liskov: Una clase hija debe poder sustituir a su clase padre sin provocar errores ni alterar algo en el sistema
- segregacion de interfaces: Una clase no deberia verse obligada a implementar metodos que no necesite
- inversion de dependencias: Los modulos de alto nivel no deben depender de modulos de bajo nivel

## PATRONES

- Strategy: Permite definir formas de realizar una tarea y cambiar sin modificar la clase principal que los utiliza
- Observer: Permite que un objeto notifique automaticamente a otros objetos cuando ocurre un cambio en su estado
- Factory Method: Permite crear objetos sin que el codigo que los usa tenga que estar conociendo todos los detalles
- Adapter: Permite que 2 clases o sistemas con interfaces incompatibles puedan trabajar juntos mediante un componente intermediario
- Decorator: Permite agregar nuevas funcionalidades o comportamientos a un objeto sin modificar su clase original
- Repository: Es un patron que permite separar la logica de acceso a datos de la logica principal del negocio

## HABITOS DE CODIGO LIMPIO

- nombres que revelan la intencion: Consiste en utilizar nombres descriptivos para variables, funciones y clases, de manera que su proposito sea evidente
- funciones pequenas: Consiste en crear funciones que realicen tareas especificas evitando que una sola funcion tenga demasiadas responsabilidades
- manejo claro de errores: Consiste en identificar, controlar y comunicar correctamente los errores que pueden ocurrir durante la ejecucion de un programa
- comentarios que explican el porque: Los comentarios deben explicar las razones de una decision de programacion especialmente cuando la logica no es evidente
- convenciones de nomenclatura:
  - camelCase: Primera palabra en minuscula y la siguiente inicial en mayuscula
  - PascalCase: Todas las palabras empiezan con mayuscula
  - snake_case: Palabras separadas con barra_baja
  - UPPER_SNAKE_CASE: Palabras en mayuscula separadas por barra_baja
  - kebab-case: Palabras separadas con guion

## PROGRAMACION ORIENTADA A OBJETOS

- POO: Es el paradigma que utiliza clases y objetos como elementos fundamentales para construir aplicaciones
- clase: Es una plantilla que define los atributos y metodos que tendran los objetos que se creen a partir de ella
- atributo: Es una variable que pertenece a una clase u objeto y permite almacenar sus caracteristicas o informacion
- metodo: Es una funcion definida dentro de una clase que representa una accion que puede realizar un objeto
- constructor: Es un metodo especial que se ejecuta automaticamente cuando se crea una nueva instancia de una clase (inicializa los atributos)
- destructor: Es un mecanismo que permite ejecutar acciones cuando un objeto esta siendo destruido o liberado de memoria
- objeto (instancia de una clase): Es una entidad creada a partir de una clase. Tiene sus propios valores para los atributos y puede ejecutar los metodos definidos en ella
- abstraccion: Consiste en representar las caracteristicas y comportamientos esenciales de un objeto ocultando los detalles internos que no son necesarios para utilizarlo
- encapsulamiento: Consiste en proteger los datos internos de un objeto y controlar el acceso a ellos
- herencia: Es un mecanismo que permite que una clase adquiera atributos y metodos de otra clase pudiendo reutilizarlas
- polimorfismo: Es la capacidad de utilizar una misma interfaz o metodo con diferentes comportamientos dependiendo del objeto que lo implemente

## APLICACION AL PROYECTO

- OBSERVER: Para el modulo de notificaciones en tiempo real para alertar a las tiendas cuando un cliente publica una solicitud de repuesto.
- STRATEGY: En el modulo de logistica para el retiro presencial en la tienda y el envio a domicilio sin modificar la clase principal de reserva.
- RESPONSABILIDAD UNICA: El sistema se divide en clases dedicadas exclusivamente a una tarea (por ejemplo notificaciones por un lado y entregas por otro).

### TERMINO QUE NO APARECE

- ADAPTER: No aparece porque el sistema construye interfaces propias desde cero, y como no existe integracion con otros sistemas externos ni pagos en linea no se necesita adaptar interfaces.

### CONVENCION DE NOMENCLATURA DEL LENGUAJE DEL PROYECTO (Python)

Como el proyecto esta en Python se usa la convencion del lenguaje:

- Clases: PascalCase (ejemplo: SolicitudRepuesto, GestorCotizaciones)
- Funciones y metodos: snake_case (ejemplo: publicar_solicitud, reservar_oferta)
- Variables: snake_case (ejemplo: precio_bob, tiempo_entrega_hrs)
- Constantes: UPPER_SNAKE_CASE (ejemplo: ESTADO_ABIERTA, COSTO_BASE_ENVIO_BOB)
