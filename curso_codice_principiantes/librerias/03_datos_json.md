# Librería `datos_json` (verificado)

```codice
importar "datos_json" como dj
```

## Funciones

`codificar(valor, bonito=falso)`, `decodificar(texto)`, `guardar(ruta,valor)`, `cargar(ruta)`, `es_valido(texto)`, `bonito(valor)`.

## Ejemplo ejecutado

```codice
importar "datos_json" como dj
variable d = {"nombre": "Ana", "edad": 30}
variable t = dj.codificar(d, verdadero)
imprimir(dj.es_valido(t))
variable x = dj.decodificar(t)
imprimir(x["nombre"])
variable r = "C:/Users/YazLyz/AppData/Local/hermes/cache/scratch/curso_temp/d.json"
dj.guardar(r, d)
imprimir(dj.cargar(r)["edad"])
```

Salida real:

```
verdadero
Ana
30
```

También existen las nativas `json_codificar(valor, bonito=falso)` y `json_decodificar(texto)`.
