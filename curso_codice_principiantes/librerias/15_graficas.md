# Librería `graficas`

```codice
importar "graficas" como graficas
```

Permite añadir gráficas a un **reporte PDF** o dibujarlas en un **lienzo** de interfaz.

## Funciones

Para PDF (necesitan un `reporte` creado con `reportes_pdf.nuevo`):

- `barras(reporte, categorias, valores, titulo="")`
- `lineas(reporte, categorias, valores, titulo="")`
- `pastel(reporte, categorias, valores, titulo="")`

Para lienzo (`qt6.lienzo` o `escritorio.tela`):

- `barras_tela(tela, categorias, valores, ancho, alto, margen=30, color="azul")`
- `lineas_tela(tela, categorias, valores, ancho, alto, margen=30, color="rojo")`
- `pastel_tela(tela, categorias, valores, centro_x, centro_y, radio, colores=nulo)`

## Ejemplo en PDF

```codice
importar "reportes_pdf" como pdf
importar "graficas" como graficas

variable r = pdf.nuevo("graficas.pdf", "Ventas")
graficas.barras(r, ["Ene", "Feb", "Mar"], [10, 25, 18], "Ventas trimestrales")
pdf.guardar(r)
imprimir("PDF con grafica creado")
```

> Esta librería también está disponible dentro de `reportes_pdf`: `pdf.barras(...)`, `pdf.lineas(...)`, `pdf.pastel(...)` usan la misma implementación.
