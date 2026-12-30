# Lección 5: Entrada y salida

## Mostrar mensajes

```codice
imprimir("Hola")               # imprime con salto de línea
escribir("Hola")               # imprime sin salto de línea
imprimir("\n")                # línea en blanco
```

## Leer datos

```codice
variable nombre = leer("Escribe tu nombre: ")
variable edad = leer("Escribe tu edad: ")
```

`leer` siempre devuelve un **texto**. Para convertir a número:

```codice
variable edad_num = entero(edad)
```

## Ejemplo completo

```codice
variable nombre = leer("Tu nombre: ")
variable año = leer("Año de nacimiento: ")
variable edad = entero(2026) - entero(año)
imprimir("Hola, " + nombre + ". Tienes " + texto(edad) + " años.")
```

## Ejercicio

Pide tres números y muestra su promedio.

> **Nota:** Para sumar usa `+`, luego divide por `3`.
