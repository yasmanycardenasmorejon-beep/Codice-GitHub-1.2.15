# Librería `fechas` (verificado)

```codice
importar "fechas" como fechas
```

Las fechas se crean con `fechas.fecha(anio, mes, dia)` o con la nativa `hoy()`. Códice usa por dentro la biblioteca `datetime` de Python, pero tú usas estas funciones en español.

## Funciones principales

`fecha_actual()`, `hora_actual()`, `fecha(a,m,d)`, `formatear(f, formato="%d/%m/%Y")`, `sumar(f,dias)`, `restar(f,dias)`, `diferencia(f1,f2)`, `dia_de_la_semana(f)`, `nombre_del_mes(f)`, `es_bisiesto(a)`, `dias_del_mes(a,m)`, `edad(f_nac)`, `dia_del_anio(f)`, `semana_del_anio(f)`, `primer_dia_del_mes(f)`, `ultimo_dia_del_mes(f)`, `texto_larga(f)`, `es_finde(f)`, `dias_habiles(f1,f2)`.

## Ejemplo ejecutado

```codice
importar "fechas" como fechas
variable f = fechas.fecha(2026, 11, 28)
imprimir(fechas.formatear(f))
imprimir(fechas.dia_de_la_semana(f))
imprimir(fechas.es_bisiesto(2024))
imprimir(fechas.dias_del_mes(2024, 2))
imprimir(fechas.texto_larga(f))
```

Salida real:

```
28/11/2026
sabado
verdadero
29
sabado 28 de noviembre de 2026
```

## Funciones nativas relacionadas

`hoy()`, `ahora()`, `reloj()`, `tiempo()`, `esperar(segundos)`, `crear_fecha(a,m,d)`, `crear_fecha_hora(a,m,d,h,min,s)`, `sumar_dias(f,n)`, `restar_dias(f,n)`, `diferencia_dias(f1,f2)`, `dia_semana(f)`, `dia_anio(f)`, `semana_anio(f)`.

```codice
imprimir(hoy())     # 2026-11-28
imprimir(reloj())   # 19:42:01
```

> No se escribe `importar "datetime"`: ese módulo es interno del intérprete. La forma pública es esta librería y las nativas de arriba.
