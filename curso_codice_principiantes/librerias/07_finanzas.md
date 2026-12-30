# Librería `finanzas` (verificado)

```codice
importar "finanzas" como finan
```

> Ojo: el alias **`fin` no es válido** porque `fin` cierra bloques. Usa `finan` o `finanzas`.

## Funciones

`iva(m,tasa=0.16)`, `precio_con_iva(p,tasa)`, `precio_sin_iva(p,tasa)`, `retencion_iva(m,tasa)`, `descuento(p,%)`, `incremento(p,%)`, `utilidad(p,c)`, `margen(p,c)`, `punto_equilibrio(fijos,unitario,precio)`, `interes_simple(capital,tasa,anios)`, `interes_compuesto(capital,tasa,anios,capitalizaciones=1)`, `monto_compuesto(...)`, `tasa_efectiva_anual(...)`, `van(flujos,tasa)`, `tir(flujos)`, `pago_prestamo(prestamo,tasa,pagos)`, `amortizacion(...)`, `salario_por_hora(...)`, `salario_diario(...)`, `costo_total(...)`, `utilidad_neta(...)`.

## Ejemplo ejecutado

```codice
importar "finanzas" como finan
imprimir(finan.iva(100))
imprimir(finan.precio_con_iva(100))
imprimir(finan.descuento(100, 10))
imprimir(finan.interes_compuesto(1000, 0.05, 2))
```

Salida real:

```
16
116
90
102.5
```
