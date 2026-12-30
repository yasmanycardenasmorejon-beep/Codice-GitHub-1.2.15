# Capítulo especial: Redes en Códice

## Librería `red`

```codice
importar "red" como red
```

| Función | Uso |
|---|---|
| `red.obtener(url)` | Descarga el contenido como texto |
| `red.descargar(url, ruta)` | Guarda el contenido en un archivo |
| `red.json(url)` | Descarga y decodifica JSON |

## Ejemplo verificado (servidor local)

```codice
importar "red" como red
imprimir(red.obtener("http://127.0.0.1:8765/hola.txt"))
variable d = red.json("http://127.0.0.1:8765/datos.json")
imprimir(d["nombre"])
imprimir(red.descargar("http://127.0.0.1:8765/hola.txt", "bajado.txt"))
```

Salida real:

```
Hola desde el servidor local
Ana
verdadero
```

## Nativas equivalentes

```codice
imprimir(red_obtener("https://ejemplo.com"))
red_descargar("https://ejemplo.com/archivo.zip", "archivo.zip")
variable j = red_json("https://ejemplo.com/datos.json")
```

## Receta: consumir una API JSON

```codice
importar "red" como red
importar "datos_json" como dj

variable datos = red.json("https://api.ejemplo.com/items")
variable primer = datos[0]
imprimir(primer["nombre"])
```

## Errores

- Sin conexión: `No se pudo obtener 'URL': <urlopen error ...>`.
- URL que devuelve HTML cuando esperas JSON: error de decodificación. Usa `red.obtener` y luego `json_decodificar` si hace falta.
- Códice no tiene servidores HTTP nativos: solo es **cliente**.

## Seguridad

Nunca pongas contraseñas o tokens directamente en el código. Lee la clave con `sistema.variable_entorno("NOMBRE_CLAVE")` (librería `sistema`).
