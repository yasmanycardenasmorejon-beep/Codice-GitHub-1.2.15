# Lección 3: Tipos de datos

Códice reconoce automáticamente varios tipos:

| Tipo      | Ejemplo                |
|-----------|------------------------|
| `texto`   | `"Hola"`               |
| `numero`  | `3.14`                 |
| `entero`  | `42`                   |
| `logico`  | `verdadero`            |
| `nulo`    | `nulo`                 |

## Convertir tipos

```codice
variable texto = "123"
variable numero = entero(texto)   # 123
variable texto2 = texto(numero)   # "45"
```

## Operadores de comparación

```codice
variable a = 5
variable b = 10
imprimir(a < b)          # verdadero
imprimir(a == 5)         # verdadero
imprimir(a != b)         # verdadero
```

## Operadores lógicos

```codice
variable x = 7
imprimir(x > 3 y x < 10)   # verdadero
imprimir(no(x > 10))       # verdadero
```

> **Nota:** Los operadores lógicos son `y`, `o`, `no`.

## Ejercicio

Pide dos números y muestra si su suma es mayor que 100.

> **Consejo:** Usa `leer` para capturar datos.
