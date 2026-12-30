# Lección 11: Diccionarios

Un diccionario almacena **clave → valor**.

## Crear un diccionario

```codice
variable persona = {
    "nombre": "Ana",
    "edad": 30,
    "ciudad": "Madrid"
}
```

## Acceder a un valor

```codice
imprimir(persona["nombre"])   // Ana
```

## Modificar un valor

```codice
persona["edad"] = 31
```

## Añadir un par clave-valor

```codice
persona["telefono"] = "123-456"
```

## Métodos útiles

| Método | Descripción |
|--------|-------------|
| `claves()` | Devuelve las claves |
| `valores()` | Devuelve los valores |
| `items()` | Devuelve pares clave-valor |
| `tiene(clave)` | Comprueba existencia |
| `eliminar(clave)` | Elimina la clave |
| `longitud()` | Número de pares |
| `limpiar()` | Vacía el diccionario |
| `copiar()` | Copia el diccionario |

## Ejercicio

Crea un diccionario que represente un libro:

```codice
variable libro = {
    "titulo": "Cien años de soledad",
    "autor": "Gabriel García Márquez",
    "año": 1967
}
```

1. Muestra el título.
2. Añade la clave `idioma` con valor `"español"`.
3. Elimina la clave `año`.
4. Muestra cuántos pares hay.

> **Nota:** Los diccionarios no tienen orden garantizado.
