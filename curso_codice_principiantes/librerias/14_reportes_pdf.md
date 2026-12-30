# Librería `reportes_pdf` (verificado)

```codice
importar "reportes_pdf" como pdf
```

## Funciones

`nuevo(ruta, titulo="", pagina="carta")`, `titulo(r,t)`, `subtitulo(r,t)`, `encabezado(r,t)`, `parrafo(r,t)`, `nota(r,t)`, `linea(r)`, `espacio(r,n)`, `saltar(r)`, `tabla(r,filas,anchos)`, `tabla_encabezado(r,cab,filas,anchos)`, `imagen(r,ruta,ancho,alto)`, `lista(r,elementos)`, `barras(...)`, `lineas(...)`, `pastel(...)`, `guardar(r)`, `reporte_tabla(...)`, `reporte_texto(...)`.

## Ejemplo ejecutado

```codice
importar "reportes_pdf" como pdf
variable r = pdf.nuevo("C:/Users/YazLyz/AppData/Local/hermes/cache/scratch/curso_temp/ejemplo.pdf", "Prueba")
pdf.parrafo(r, "Hola desde Codice")
pdf.guardar(r)
imprimir("pdf creado")
```

Salida real:

```
pdf creado
```

Requiere `reportlab`, que ya viene dentro del instalador (no necesitas instalar Python).
