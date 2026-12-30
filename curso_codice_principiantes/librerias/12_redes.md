# Librería `red` / Redes (verificado con servidor local)

```codice
importar "red" como red
```

Tres funciones:

- `red.obtener(url)` → devuelve el contenido de la URL como texto.
- `red.descargar(url, ruta)` → guarda el contenido en un archivo; devuelve `verdadero` si funciona.
- `red.json(url)` → obtiene la URL y la decodifica como JSON.

## Ejemplo ejecutado (servidor HTTP local)

```codice
importar "red" como red
imprimir(red.obtener("http://127.0.0.1:8765/hola.txt"))
variable d = red.json("http://127.0.0.1:8765/datos.json")
imprimir(d["nombre"])
imprimir(red.descargar("http://127.0.0.1:8765/hola.txt",
    "C:/Users/YazLyz/AppData/Local/hermes/cache/scratch/red_local/bajado.txt"))
```

Salida real:

```
Hola desde el servidor local
Ana
verdadero
```

> Se levantó un servidor HTTP local para la prueba: no se usó internet.

## Funciones nativas equivalentes

El intérprete también registra directamente:

| Nativa | Igual que |
|---|---|
| `red_obtener(url)` | `red.obtener(url)` |
| `red_descargar(url, ruta)` | `red.descargar(url, ruta)` |
| `red_json(url)` | `red.json(url)` |

## Ejemplo con API pública (requiere internet)

```codice
importar "red" como red
variable datos = red.json("https://api.example.com/productos")
imprimir(datos)
```

Si no hay conexión o la URL no existe, Códice lanza un error de ejecución:

```
No se pudo obtener 'URL': ...
```

Código de ejemplo para redes: `ejemplos/red_ejemplo.codice` del repo (si está presente).
