# Lección 8: Funciones

Una función es un bloque de código que se puede reutilizar.

## Definir una función

```codice
funcion saludar(nombre)
    retornar "Hola, " + nombre
fin
```

## Llamar una función

```codice
imprimir(saludar("Ana"))
```

## Función con varios parámetros

```codice
funcion sumar(a, b)
    retornar a + b
fin

imprimir(sumar(3, 4))   # 7
```

## Función sin parámetros

```codice
funcion dia_actual()
    retornar "Lunes"   # ejemplo
fin

imprimir(dia_actual())
```

## Funciones anónimas

Se usan en métodos como `mapear` y `filtrar`.

```codice
variable doble = [1, 2, 3].mapear(funcion(x) retornar x * 2 fin)
imprimir(doble)   # [2, 4, 6]
```

## Ejercicio

1. Define una función `area_rectangulo(base, altura)`.
2. Define una función `es_par(n)` que devuelva `verdadero` si `n` es par.

> **Consejo:** Usa `%` para obtener el módulo.
