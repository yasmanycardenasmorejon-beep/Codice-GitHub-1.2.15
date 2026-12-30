# Librería `compresion` (verificado)

```codice
importar "compresion" como comp
```

## Funciones

`comprimir_zip(archivos, destino)`, `descomprimir_zip(origen, destino)`, `contenido_zip(origen)`.

## Ejemplo ejecutado

```codice
importar "compresion" como comp
importar "archivos" como archivos
variable d = "C:/Users/YazLyz/AppData/Local/hermes/cache/scratch/curso_temp"
variable z = d + "/curso.zip"
variable f1 = d + "/a.txt"
archivos.escribir(f1, "contenido a")
imprimir(comp.comprimir_zip([f1], z))
imprimir(comp.contenido_zip(z))
variable out = d + "/descomprimido"
comp.descomprimir_zip(z, out)
imprimir(archivos.existe(out + "/a.txt"))
```

Salida real:

```
verdadero
["a.txt"]
verdadero
```
