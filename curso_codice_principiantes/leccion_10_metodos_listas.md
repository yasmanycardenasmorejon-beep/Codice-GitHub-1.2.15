# Lección 10: Métodos de listas y funciones útiles

## Métodos comunes

| Método | Descripción |
|--------|-------------|
| `agregar(valor)` | Añade un elemento al final |
| `eliminar(indice)` | Elimina el elemento en la posición |
| `limpiar()` | Vacía la lista |
| `copiar()` | Devuelve una copia |
| `contiene(valor)` | Devuelve `verdadero` si está |
| `invertir()` | Invierte el orden |
| `ordenar()` | Ordena los elementos |
| `slice(inicio, fin)` | Extrae una parte |
| `longitud()` | Número de elementos |
| `indice(valor)` | Posición de un elemento |
| `concatenar(lista)` | Une con otra lista |
| `sumar()` | Suma todos los números |
| `promedio()` | Promedio aritmético |
| `maximo()` / `minimo()` | Valores mayor / menor |

## Función `mapear`

Aplica una función a cada elemento.

```codice
variable nums = [1, 2, 3, 4]
variable dobles = nums.mapear(funcion(x) retornar x * 2 fin)
imprimir(dobles)   # [2, 4, 6, 8]
```

## Función `filtrar`

Selecciona elementos que cumplen una condición.

```codice
variable nums = [1, 2, 3, 4, 5, 6]
variable pares = nums.filtrar(funcion(x) retornar x mod 2 == 0 fin)
imprimir(pares)   # [2, 4, 6]
```

## Función `reducir`

Reduce la lista a un único valor.

```codice
variable nums = [1, 2, 3, 4]
variable suma = nums.reducir(funcion(a, b) retornar a + b fin)
imprimir(suma)   # 10
```

## Función `sin_repetidos`

Elimina duplicados.

```codice
variable nums = [1, 2, 2, 3, 1]
imprimir(nums.sin_repetidos())   # [1, 2, 3]
```

## Ejercicio

1. Crea una lista de números del 1 al 10.
2. Usa `mapear` para obtener su cuadrado.
3. Usa `filtrar` para quedarte solo con los pares.
4. Usa `reducir` para sumarlos.
5. Muestra el resultado final.

> **Prueba:** Imprime cada paso.
