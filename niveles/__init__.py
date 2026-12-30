# -*- coding: utf-8 -*-
"""Paquete de datos de niveles del juego Codice.

Contenido: NIVELES (lista de diccionarios), NIVELES_BY_ID (busqueda por id),
y la lista de secciones temáticas.
"""
from niveles.niveles import (
    NIVELES,
    _saludo, _andenes, _saltos, _operadores, _contrasena, _escaner,
    _señales, _calculadora, _agenda, _biblioteca, _facturas,
    _reporte, _mensajero, _escritorio,
)

__all__ = [
    "NIVELES", "_saludo", "_andenes", "_saltos", "_operadores",
    "_contrasena", "_escaner", "_señales", "_calculadora", "_agenda",
    "_biblioteca", "_facturas", "_reporte", "_mensajero", "_escritorio",
]

def por_id(nid):
    for n in NIVELES:
        if n["id"] == nid:
            return n
    return None
