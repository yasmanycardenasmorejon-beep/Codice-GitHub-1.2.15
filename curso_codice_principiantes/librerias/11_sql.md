# Librería `base_de_datos` / SQL (verificado)

```codice
importar "base_de_datos" como bd
```

Códice usa **SQLite** por dentro. No necesitas instalar nada: la base de datos viene incluida en el intérprete.

## Conexión

- `bd.conectar("archivo.db")` → abre o crea un archivo de base de datos.
- `bd.en_memoria()` → base temporal en memoria (se borra al cerrar).
- `bd.cerrar(conn)` → cierra la conexión.

## Funciones

`ejecutar_sql(conn, sql, parametros=[])`, `consultar(conn, sql, parametros=[])`, `ejecutar_varios(conn, sql, filas)`, `tablas(conn)`, `columnas(conn,tabla)`, `ultimo_id(conn)`, `filas_afectadas(conn)`, `existe_tabla(conn,tabla)`, `crear_tabla(conn,tabla,columnas_def)`, `insertar(conn,tabla,datos)`, `insertar_varios(conn,tabla,registros)`, `seleccionar(conn,tabla,donde="",parametros=[])`, `actualizar(conn,tabla,datos,donde,parametros=[])`, `eliminar(conn,tabla,donde,parametros=[])`, `contar(conn,tabla)`, `primero(conn,tabla)`, `transaccion(conn,accion)`, `vaciar_tabla(conn,tabla)`, `eliminar_tabla(conn,tabla)`.

## Ejemplo ejecutado

```codice
importar "base_de_datos" como bd
variable conn = bd.en_memoria()
bd.ejecutar_sql(conn, "CREATE TABLE alumnos (id INTEGER PRIMARY KEY, nombre TEXT, nota REAL)")
bd.insertar(conn, "alumnos", {"nombre": "Ana", "nota": 9.5})
bd.insertar(conn, "alumnos", {"nombre": "Luis", "nota": 7.0})
imprimir(bd.contar(conn, "alumnos"))
variable filas = bd.consultar(conn, "SELECT nombre, nota FROM alumnos WHERE nota > ?", [8])
imprimir(filas)
imprimir(bd.columnas(conn, "alumnos"))
bd.cerrar(conn)
```

Salida real:

```
2
[{"nombre": "Ana", "nota": 9.5}]
[{"nombre": "id", "tipo": "INTEGER", "obligatorio": falso, "primaria": verdadero}, {"nombre": "nombre", "tipo": "TEXT", "obligatorio": falso, "primaria": falso}, {"nombre": "nota", "tipo": "REAL", "obligatorio": falso, "primaria": falso}]
```

## Consultas con parámetros

Usa `?` como marcador y pasa los valores en una lista. Así evitas problemas con comillas:

```codice
variable filas = bd.consultar(conn, "SELECT * FROM alumnos WHERE nombre = ?", ["Ana"])
```

## Transacciones

```codice
variable ok = bd.transaccion(conn, funcion()
    bd.insertar(conn, "alumnos", {"nombre": "Marta", "nota": 8})
fin)
imprimir(ok)
```

Si la función falla, la transacción se deshace automáticamente.
