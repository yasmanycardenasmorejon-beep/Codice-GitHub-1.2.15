# Librería `listas` (verificado)

```codice
importar "listas" como listas
```

## Funciones

`mapear(lista,f)`, `filtrar(lista,f)`, `reducir(lista,f,inicial=nulo)`, `ordenar(lista)`, `ordenar_por(lista,f)`, `unir(lista,sep="")`, `aplanar(listas)`, `sin_repetidos(lista)`, `contiene(lista,e)`, `indice(lista,e)`, `maximo(lista)`, `minimo(lista)`, `suma(lista)`, `producto(lista)`, `grupos(lista,n)`, `particiones(lista,n)`, `mezclar(lista)`, `intercalar(a,b)`, `combinar_listas(a,b)`, `combinaciones(lista,k)`, `permutaciones(lista)`, `frecuencias(lista)`.

## Ejemplo ejecutado

```codice
importar "listas" como listas
imprimir(listas.mapear([1,2,3], funcion(x) retornar x*2 fin))
imprimir(listas.filtrar([1,2,3,4], funcion(x) retornar x mod 2 == 0 fin))
imprimir(listas.reducir([1,2,3,4], funcion(a,b) retornar a+b fin))
imprimir(listas.ordenar([3,1,2]))
imprimir(listas.sin_repetidos([1,2,2,3]))
imprimir(listas.maximo([4,9,2]))
imprimir(listas.frecuencias(["a","b","a"]))
```

Salida real:

```
[2, 4, 6]
[2, 4]
10
[1, 2, 3]
[1, 2, 3]
9
{"a": 2, "b": 1}
```
