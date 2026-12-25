# Objetivo

En la clase anterior desarrollamos una aplicación capaz de gestionar productos
y almacenarlos en una base de datos. En esta segunda clase vamos a trabajar 
con esos datos para generar información útil para el usuario. Además,
vamos a comprobar automáticamente que nuestra aplicación funciona.

# Librerías

* pandas
* matplotlib
* pytest

# Repaso conceptos

Un DataFrame es una estructura de datos orginaza en filas y columnas. En este caso,
vamos a utilizar pandas con la información recuperada de SQLite.

También utilizamos Path, que nos permite trabajar con rutas de archivos sin depender
de la carpeta desde el que ejecutamos el programa.

Siempre recordar que no todos los gráficos sirven para representar la misma información.
El grafico de barras permite comparar cantidades de productos, mientras que el gráfico
circular permite visualizar que porcentaje del valor económico corresponde a cada
producto.

También se ha contemplado el caso en el que la base de datos esté vacía o todos los productos
tengan stock 0.