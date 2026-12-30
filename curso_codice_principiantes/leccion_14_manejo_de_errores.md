# Lección 14: Manejo de errores

A veces ocurren errores inesperados. Códice permite manejarlos con `intentar` y `atrapar`.

## Bloque `intentar`

```codice
intentar
    variable x = entero(leer("Número: "))
    imprimir("El número es " + texto(x))
fin
```

## `atrapar`

```codice
intentar
    variable x = entero(leer("Número: "))
    imprimir("El número es " + texto(x))
atrapar e
    imprimir("Error: " + e)
fin
```

La variable `e` contiene el mensaje de error.

## `finalmente`

Se ejecuta siempre.

```codice
intentar
    // código que puede fallar
trapar e
    imprimir("Ocurrió un error: " + e)
fin
```

## Ejercicio

1. Pide dos números y divide el primero entre el segundo.
2. Captura errores de división por cero.
3. Asegúrate de que el programa no se cierre inesperadamente.

> **Dato:** El intérprete lanza errores de tipo `DivisionPorCero`, `ValorNoEntero`, etc.
