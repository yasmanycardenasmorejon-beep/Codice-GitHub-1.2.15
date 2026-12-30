# Capítulo especial: SQL en Códice

Códice habla SQL a través de la librería `base_de_datos` (SQLite embebido). Todo está incluido en el instalador.

## 1. Abrir una base de datos

```codice
importar "base_de_datos" como bd
variable conn = bd.conectar("C:/Users/YazLyz/AppData/Local/hermes/cache/scratch/escuela.db")
```

Para no crear archivos:

```codice
variable conn = bd.en_memoria()
```

## 2. Crear tablas

```codice
variable columnas = {
    "id": "INTEGER PRIMARY KEY",
    "nombre": "TEXT",
    "nota": "REAL"
}
bd.crear_tabla(conn, "alumnos", columnas)
imprimir(bd.existe_tabla(conn, "alumnos"))
```

## 3. Insertar datos

Forma cómoda (diccionario):

```codice
variable id1 = bd.insertar(conn, "alumnos", {"nombre": "Ana", "nota": 9.5})
imprimir(id1)
```

Varios registros a la vez:

```codice
bd.insertar_varios(conn, "alumnos", [
    {"nombre": "Luis", "nota": 7.0},
    {"nombre": "Marta", "nota": 8.5}
])
```

## 4. Consultar (SELECT)

SQL directo con parámetros:

```codice
variable filas = bd.consultar(conn,
    "SELECT nombre, nota FROM alumnos WHERE nota >= ? ORDER BY nota DESC", [8])
para cada fila en filas
    imprimir(fila["nombre"] + ": " + texto(fila["nota"]))
fin
```

Atajo sin escribir SQL:

```codice
imprimir(bd.seleccionar(conn, "alumnos", "nota > ?", [8]))
imprimir(bd.contar(conn, "alumnos"))
imprimir(bd.primero(conn, "alumnos"))
```

## 5. Actualizar y borrar

```codice
bd.actualizar(conn, "alumnos", {"nota": 10}, "nombre = ?", ["Ana"])
bd.eliminar(conn, "alumnos", "nota < ?", [7])
```

## 6. Transacciones

```codice
variable ok = bd.transaccion(conn, funcion()
    bd.insertar(conn, "alumnos", {"nombre": "Paco", "nota": 6})
fin)
imprimir(ok)
```

## 7. Cerrar

```codice
bd.cerrar(conn)
```

## Resumen verificado

El ejemplo completo de `librerias/11_sql.md` se ejecutó y devolvió:

```
2
[{"nombre": "Ana", "nota": 9.5}]
[... columnas de la tabla ...]
```

## Errores comunes

- `bd.columnas(conn, "")` → lanza `Error en la base de datos: se requiere el nombre de una tabla real`. Usa `bd.tablas(conn)` para ver las tablas.
- No poner `?` y pasar parámetros → los valores no se sustituyen.
- Usar `as` en el import → error de sintaxis; es `como`.
