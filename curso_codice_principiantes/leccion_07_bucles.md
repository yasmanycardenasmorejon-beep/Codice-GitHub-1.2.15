# Lección 7: Bucles

## `mientras`

Repite mientras se cumpla una condición.

```codice
variable i = 0
mientras i < 5
    imprimir(i)
    i = i + 1
fin
```

Imprime: `0 1 2 3 4`

## `para`

Repite un número conocido de veces.

```codice
para i en rango(1, 5)
    imprimir(i)
fin
```

Imprime: `1 2 3 4 5`

## `para cada`

Recorre cada elemento de un conjunto.

```codice
para cada palabra en ["sol", "luna", "estrella"]
    imprimir(palabra)
fin
```

Imprime: `sol luna estrella`

## `romper` y `continuar`

```codice
variable i = 0
mientras verdadero
    i = i + 1
    si i == 3
        romper
    fin
    si i == 2
        continuar
    fin
    imprimir(i)
fin
```

Imprime: `1 3`

## Ejercicio

1. Muestra los primeros 12 números pares.
2. Suma los números del 1 al 100.

> **Dato:** `rango(inicio, fin)` incluye `fin`.
