# Objetivo

Nuestro objetivo es realizar pruebas automatizadas dentro de una misma
aplicación.

Hasta ahora hemos desarrollado interfaces gráficas con PySide6 y hemos 
comprobado su funcionamiento ejecutando la aplicación manualmente.
Hoy vamos a aprender a automatizar estas comprobaciones, simulando incluso
las acciones que realiza un usuario sobre nuestro botones y campos de texto.

# Ejercicio para casa

Una empresa necesita desarrollar una aplicación de escritorio que permita calcular
el precio final de un produccto después de un aplicar un porcentaje de descuento.

Precio  Descuento   Resultado
100     20          80
200     50          100
100     0           100
-100    20          ERROR
100     -10         ERROR
100     120         ERROR
abc     20          ERROR
Vacío   20          ERROR

Simplemente hacer las pruebas con el unitest y pytest, sin necesidad de utilizar las pruebas gráficas.