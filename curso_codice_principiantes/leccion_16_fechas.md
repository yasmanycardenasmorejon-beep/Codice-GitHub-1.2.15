# Lección 16: Fechas y horas

Códice incluye la funcionalidad de `datetime`, pero **no como módulo importable**: se usa mediante la librería `fechas` y funciones nativas.

## Librería `fechas`

```codice
importar "fechas" como fechas

variable f = fechas.fecha(2026, 11, 28)
imprimir(fechas.formatear(f))           # 28/11/2026
imprimir(fechas.dia_de_la_semana(f))    # sabado
imprimir(fechas.es_bisiesto(2024))      # verdadero
imprimir(fechas.dias_del_mes(2024, 2))  # 29
imprimir(fechas.texto_larga(f))         # sabado 28 de noviembre de 2026
```

Salida verificada al ejecutarlo con el intérprete del proyecto:

```
28/11/2026
sabado
verdadero
29
sabado 28 de noviembre de 2026
```

## Funciones nativas (sin importar nada)

| Función | Resultado |
|---|---|
| `hoy()` | `2026-11-28` |
| `ahora()` | Fecha y hora completa |
| `reloj()` | `19:42:01` |
| `tiempo()` | Segundos epoch |
| `esperar(2)` | Pausa 2 segundos |
| `crear_fecha(2026, 11, 28)` | Objeto fecha |
| `crear_fecha_hora(2026, 11, 28, 10, 30, 0)` | Objeto fecha/hora |
| `sumar_dias(f, 5)` / `restar_dias(f, 5)` | Desplaza la fecha |
| `diferencia_dias(f1, f2)` | Días entre fechas |
| `dia_semana(f)` | 0=lunes … 6=domingo |
| `dia_anio(f)` | Día del año |
| `semana_anio(f)` | Semana del año |

## Ejercicio

1. Muestra la fecha de hoy con formato `dd/mm/aaaa`.
2. Calcula cuántos días faltan para tu cumpleaños.
3. Indica si el año actual es bisiesto.

> ampliación: `librerias/01_fechas.md` dentro de la carpeta del curso.
