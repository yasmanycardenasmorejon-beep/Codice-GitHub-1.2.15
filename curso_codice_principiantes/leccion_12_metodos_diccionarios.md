# Lección 12: Métodos de diccionarios y funciones útiles

## `claves()`

```codice
variable persona = {
    "nombre": "Ana",
    "edad": 31
}
imprimir(persona.claves())   // ["nombre", "edad"]
```

## `valores()`

```codice
imprimir(persona.valores())   // ["Ana", 31]
```

## `items()`

```codice
para cada par in persona.items()
    imprimir(par[0] + ": " + texto(par[1]))
fin
```

## `tiene()`

```codice
imprimir(persona.tiene("nombre"))   // verdadero
imprimir(persona.tiene("tel"))      // falso
```

## `eliminar()`

```codice
persona.eliminar("edad")
```

## Función `mapear` en diccionario

Aunque las claves no se pueden cambiar, podemos transformar valores.

```codice
variable notas = {
    "matemáticas": 7,
    "historia": 5,
    "lengua": 9
}

// Aumentar todas las notas en 0.5
para cada clave in notas.claves()
    notas[clave] = notas[clave] + 0.5
fin
```

## Función `filtrar` en diccionario

```codice
variable mayores = {}
para cada clave in notas.claves()
    si notas[clave] >= 7
        mayores[clave] = notas[clave]
    fin
fin
```

## Ejercicio

1. Crea un diccionario `ventas` con los meses como claves y el monto como valor.
2. Usa `claves()` para mostrar los meses.
3. Usa `valores()` para calcular el total de ventas (puedes usar `reducir`).
4. Elimina el mes con menor cantidad.

> **Consejo:** Puedes usar `mapear` para crear una copia transformada.
