# Librería `textos` (verificado)

```codice
importar "textos" como txt
```

## Funciones

`titulo(t)`, `oracion(t)`, `repetir(t,n)`, `alinear_izquierda/derecha/centrar(t,ancho,relleno)`, `contar_palabras(t)`, `contar_lineas(t)`, `contar_ocurrencias(t,sub)`, `indice_de(t,sub,desde)`, `es_palindromo(t)`, `palindromo(t)`, `quitar_acentos(t)`, `limpiar(t)`, `cortar(t,n)`, `iniciales(t)`, `nombre_propio(t)`, `formatear_numero(v,decimales)`, `separar_miles(t)`, `validar_correo(t)`, `primeras_palabras(t,n)`.

## Ejemplo ejecutado

```codice
importar "textos" como txt
variable t = "  Hola Mundo  "
imprimir(txt.limpiar(t))
imprimir(txt.titulo("hola mundo"))
imprimir(txt.contar_palabras("uno dos tres"))
imprimir(txt.es_palindromo("reconocer"))
imprimir(txt.quitar_acentos("áéíóú"))
imprimir(txt.formatear_numero(1234.567, 2))
```

Salida real:

```
Hola Mundo
Hola Mundo
3
verdadero
aeiou
1,234.57
```
