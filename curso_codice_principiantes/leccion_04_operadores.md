# Lección 4: Operadores (tipos y uso)

Un **operador** es un símbolo o palabra que realiza una operación entre uno o varios valores (operandos). Códice tiene operadores aritméticos, de comparación, lógicos, de pertenencia y de asignación.

## 1. Operadores aritméticos

| Operador | Palabra clave | Significado | Ejemplo | Resultado |
|----------|---------------|-------------|---------|-----------|
| `+` | — | Suma (o concatenación de texto) | `5 + 3` / `"Hola " + "Ana"` | `8` / `"Hola Ana"` |
| `-` | — | Resta / signo negativo | `10 - 4` / `-5` | `6` / `-5` |
| `*` | — | Multiplicación | `3 * 7` | `21` |
| `/` | — | División (real) | `15 / 4` | `3.75` |
| `//` | `div` | División entera | `15 div 4` | `3` |
| `%` | `mod` | Módulo (resto) | `15 mod 4` | `3` |
| `^` | — | Potencia | `2 ^ 3` | `8` |

> `//` equivale a `div`; `%` equivale a `mod`. `^` es potencia (no `**`).

```codice
variable a = 10
variable b = 3
imprimir(a + b)      # 13
imprimir(a - b)      # 7
imprimir(a * b)      # 30
imprimir(a / b)      # 3.333333333333
imprimir(a div b)    # 3
imprimir(a mod b)    # 1
imprimir(2 ^ 10)     # 1024
```

## 2. Operadores de comparación (relacionales)

Devuelven `verdadero` o `falso`.

| Operador | Significado |
|----------|-------------|
| `==` | Igual que |
| `!=` | Distinto de |
| `<` | Menor que |
| `<=` | Menor o igual que |
| `>` | Mayor que |
| `>=` | Mayor o igual que |

```codice
variable x = 5
imprimir(x == 5)   # verdadero
imprimir(x != 3)   # verdadero
imprimir(x < 10)   # verdadero
imprimir(x >= 10)  # falso
```

> Para encadenar comparaciones usa `y`: `a < b y b < c`.

## 3. Operadores lógicos

| Operador | Palabra clave | Significado |
|----------|---------------|-------------|
| `y` | `tambien` | Y lógico (AND) |
| `o` | — | O lógico (OR) |
| `no` | — | NO lógico (NOT, unario) |

```codice
imprimir(verdadero y falso)   # falso
imprimir(verdadero o falso)   # verdadero
imprimir(no verdadero)        # falso
imprimir(5 > 3 y 2 < 4)       # verdadero
```

## 4. Operador de pertenencia: `en`

Comprueba si un elemento está en una lista, texto o diccionario.

```codice
imprimir(2 en [1, 2, 3])       # verdadero
imprimir("a" en "cadena")      # verdadero
imprimir("x" en {"x": 1})      # verdadero
```

## 5. Operador de asignación

El único operador de asignación es `=`. No existen `+=`, `-=`, `*=`. Para incrementar, reasigna:

```codice
variable contador = 0
contador = contador + 1
imprimir(contador)   # 1
```

## 6. Precedencia (de mayor a menor)

1. Paréntesis `( )`
2. Potencia `^`
3. Unarios `-` y `no`
4. `* / div mod`
5. `+ -`
6. Comparaciones `== != < <= > >=`
7. Pertenencia `en`
8. Y lógico `y`
9. O lógico `o`
10. Asignación `=`

```codice
variable r = 2 + 3 * 4 ^ 2   # 2 + 3*16 = 50
imprimir(r)
```

## 7. Ejercicios

1. Calcula el área de un círculo de radio `5` (usa `^` y `3.14159`).
2. Verifica si `100` es par usando `mod`.
3. Evalúa `(5 > 3) y (10 mod 3 == 1)` y muestra el resultado.
4. Cuenta cuántas veces puedes restar `3` a `20` antes de llegar a cero (usa `mientras`).
