# Librería `archivos` (verificado)

```codice
importar "archivos" como archivos
```

## Funciones

`leer(r)`, `escribir(r,contenido)`, `anexar(r,contenido)`, `leer_lineas(r)`, `escribir_lineas(r,lineas)`, `anexar_linea(r,linea)`, `existe(r)`, `es_directorio(r)`, `crear_directorio(r)`, `eliminar(r)`, `copiar(o,d)`, `mover(o,d)`, `listar(r=".")`, `tamano(r)`, `nombre(r)`, `extension(r)`, `carpeta(r)`, `absoluta(r)`, `combinar(a,b)`, `leer_json(r)`, `escribir_json(r,valor)`, `lineas_vacias(r)`, `buscar_en(r,texto)`, `carpeta_actual()`, `cambiar_carpeta(r)`.

## Ejemplo ejecutado

```codice
importar "archivos" como archivos
variable r = "C:/Users/YazLyz/AppData/Local/hermes/cache/scratch/curso_temp/prueba.txt"
archivos.escribir(r, "linea uno\nlinea dos")
imprimir(archivos.existe(r))
imprimir(archivos.leer(r))
imprimir(archivos.tamano(r) > 0)
imprimir(archivos.nombre(r))
imprimir(archivos.extension(r))
```

Salida real:

```
verdadero
linea uno
linea dos
verdadero
prueba.txt
txt
```

> Las rutas pueden usar `/` aunque estemos en Windows.
