# Lección 13: Archivos y JSON

Códice permite guardar datos en archivos y usar el formato JSON.

## Leer un archivo

```codice
variable texto = leer_archivo("datos.txt")
imprimir(texto)
```

## Escribir un archivo

```codice
escribir_archivo("salida.txt", "Hola archivo")
```

## Verificar existencia

```codice
si existe_archivo("datos.txt")
    imprimir("El archivo existe.")
fin
```

## Eliminar un archivo

```codice
eliminar_archivo("temporal.txt")
```

## Trabajar con JSON

```codice
// Crear un diccionario
variable datos = {
    "nombre": "Juan",
    "edad": 25
}

// Codificar a JSON
variable json = json_codificar(datos)
imprimir(json)

// Decodificar de JSON
variable texto_json = '{"nombre":"Ana","edad":30}'
variable persona = json_decodificar(texto_json)
imprimir(persona["nombre"])
```

## Ejemplo de guardar lista en archivo

```codice
variable numeros = [1, 2, 3, 4]
variable archivo = "numeros.json"
escribir_archivo(archivo, json_codificar(numeros))
```

## Ejercicio

1. Crea un programa que guarde tu nombre y edad en un archivo `datos.json`.
2. Luego lee el archivo e imprime los datos.
3. Elimina el archivo después de mostrarlo.

> **Nota:** `json_codificar` devuelve un texto. `json_decodificar` devuelve un diccionario o lista.
