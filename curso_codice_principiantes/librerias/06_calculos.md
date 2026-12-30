# Librería `calculos` (verificado)

```codice
importar "calculos" como cal
```

## Funciones

Estadística: `media`, `mediana`, `moda`, `varianza`, `desviacion`, `amplitud`, `percentil`, `cuartiles`, `covarianza`, `correlacion`, `regresion_lineal`, `media_geometrica`, `media_armonica`, `sumatoria`, `productoria`.

Cálculo: `derivada(f,x,h)`, `integral(f,a,b,n)`, `integral_simpson(f,a,b,n)`, `raiz_ecuacion(f,a,b)`, `newton(f,x0)`.

Matrices: `matriz(f,c,v)`, `matriz_identidad(n)`, `matriz_transpuesta(m)`, `matriz_sumar(a,b)`, `matriz_restar(a,b)`, `matriz_escalar(m,k)`, `matriz_multiplicar(a,b)`, `matriz_determinante(m)`, `matriz_inversa(m)`, `matriz_texto(m)`.

Conversiones: `convertir_temperatura(v,de,a)`, `convertir(v,de,a)`.

## Ejemplo ejecutado

```codice
importar "calculos" como cal
variable x = [1,2,3,4]
imprimir(cal.media(x))
imprimir(cal.mediana(x))
imprimir(cal.moda([1,2,2,3]))
imprimir(cal.desviacion(x))
imprimir(cal.matriz_texto(cal.matriz_identidad(2)))
```

Salida real:

```
2.5
2.5
2
1.11803398875
1  0
0  1
```
