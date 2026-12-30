# Lección 9: Listas

Una lista es una colección ordenada de elementos.

## Crear una lista

```codice
variable numeros = [1, 2, 3, 4, 5]
variable colores = ["rojo", "verde", "azul"]
```

## Acceder a elementos

```codice
variable primero = numeros[0]
variable tercero = numeros[2]
```

> Los índices comienzan en 0.

## Tamaño de la lista

```codice
imprimir(longitud(numeros))   # 5
```

## Añadir elementos

```codice
numeros.agregar(6)
```

## Modificar un elemento

```codice
numeros[0] = 10
```

## Ejercicio

Crea una lista con los números del 1 al 5, luego:

1. Añade el número 6.
2. Cambia el primer elemento a 0.
3. Muestra la lista y su longitud.

> **Prueba:** Imprime cada elemento con `para cada`.
