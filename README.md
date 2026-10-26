# Pruebas automatizadas en Urban Routes

Proyecto de automatización de pruebas para el proceso de pedir un taxi en Urban Routes.

Las ocho pruebas verifican la configuración de la ruta, la selección de la tarifa Comfort, el número de teléfono, el registro de una tarjeta, el mensaje para el conductor, la selección de manta y pañuelos, dos helados y la aparición de la ventana de busqueda de automóvil.

# Tecnologías y técnicas, que se prueba.

- Ingresar las direcciones de origen y destino
- Seleccionar la tarifa comfort.
- Registrar y confirmar el número de teléfono.
- Agregar una tarjeta como método de pago.
- Escribir un mensaje para el conductor.
- Seleccionar manta y pañuelos.
- Agregar dos helados.
- Solicitar el taxi y comprobar que aparezca la ventana de busqueda de automóvil.

# Herramientas utilizadas

Las pruebas están escritas en Python y se ejecutan con pytest. Selenium WebDriver permite interactuar con la aplicación desde Google Chrome.
El código utiliza Page Object Model para organizar los localizadores y las acciones de la página. También incluye esperas explícitas para esperar a que los elementos estén disponibles y aserciones para comprobar los resultados.

# Archivos del proyecto 

- main.py: contiene los localizadores, los métodos de la página y las pruebas
- data.py: contiene la URL de la aplicación y los datos de prueba.

# Cómo ejecutar las pruebas

Es necesario tener Pyhton y Google Chrome instalados.
Instala las dependencias desde la terminal:
bash
python -m pip install selenium pytest

Inicia el servidor de Urban Routes y actualiza la variable 'urban_routes_url' en data.py con la dirección vigente.
Después, abre la terminal en la carpeta del proyecto y ejecuta:
bash
python -m pytest main.py -v

Al terminar, la terminal mostrará el resultado de cada prueba.