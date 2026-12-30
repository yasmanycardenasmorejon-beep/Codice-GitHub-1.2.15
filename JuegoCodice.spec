# -*- mode: python ; coding: utf-8 -*-

import os
import sys

# Add the project directory to the path
sys.path.insert(0, 'd:/codice_lenguaje')

block = [
    'd:/codice_lenguaje/la_main.py',
    'd:/codice_lenguaje/guardian_misiones.py',
    'd:/codice_lenguaje/niveles/niveles.py',
    'd:/codice_lenguaje/niveles/__init__.py',
    'd:/codice_lenguaje/interprete/interprete.py',
    'd:/codice_lenguaje/interprete/nucleo.py',
    'd:/codice_lenguaje/interprete/parser.py',
    'd:/codice_lenguaje/interprete/lexer.py',
    'd:/codice_lenguaje/interprete/entorno.py',
    'd:/codice_lenguaje/interprete/errores.py',
    'd:/codice_lenguaje/interprete/control.py',
    'd:/codice_lenguaje/interprete/db.py',
    'd:/codice_lenguaje/interprete/grafica.py',
    'd:/codice_lenguaje/interprete/gui.py',
    'd:/codice_lenguaje/interprete/pdf.py',
    'd:/codice_lenguaje/interprete/reporte.py',
    'd:/codice_lenguaje/interprete/sist.py',
    'd:/codice_lenguaje/interprete/sql.py',
    'd:/codice_lenguaje/interprete/valores.py',
    'd:/codice_lenguaje/interprete/__init__.py',
]

a = Analysis(
    block,
    pathex=['d:/codice_lenguaje'],
    binaries=[],
    datas=[
        ('d:/codice_lenguaje/guardian_misiones.py', '.'),
        ('d:/codice_lenguaje/guardian_progreso.json', '.'),
        ('d:/codice_lenguaje/niveles/', 'niveles/'),
        ('d:/codice_lenguaje/_juego_bienvenida/agenda.json', '_juego_bienvenida/agenda.json'),
        ('d:/codice_lenguaje/_juego_bienvenida/biblioteca.db', '_juego_bienvenida/biblioteca.db'),
    ],
    hiddenimports=[
        'tkinter',
        '_tkinter',
        'sqlite3',
        'json',
        'math',
        'random',
        'datetime',
        'PIL',
        'PIL.Image',
        'PIL.ImageDraw',
    ],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[
        'PySide6',
        'PySide6.QtCore',
        'PySide6.QtGui',
        'PySide6.QtWidgets',
    ],
    noarchive=False,
    optimize=0,
)

pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='JuegoCodice',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
