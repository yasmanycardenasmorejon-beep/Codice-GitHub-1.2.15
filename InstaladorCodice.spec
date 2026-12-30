# -*- mode: python ; coding: utf-8 -*-
# Generado por generar_specs.py -- no editar a mano.
import os

RAIZ = SPECPATH

datas = [(os.path.join(RAIZ, 'build', 'dist', 'codice.exe'), '.'), (os.path.join(RAIZ, 'build', 'dist', 'codice_app.exe'), '.'), (os.path.join(RAIZ, 'build', 'dist', 'CodiceIDE.exe'), '.'), (os.path.join(RAIZ, 'build', 'dist', 'CodiceDesigner.exe'), '.'), (os.path.join(RAIZ, 'build', 'dist', 'CompiladorCodice.exe'), '.'), (os.path.join(RAIZ, 'build', 'dist', 'DesinstaladorCodice.exe'), '.'), (os.path.join(RAIZ, 'interprete'), 'interprete'), (os.path.join(RAIZ, 'codice.py'), '.'), (os.path.join(RAIZ, 'sistema_operativo'), 'sistema_operativo'), (os.path.join(RAIZ, 'plantillas'), 'plantillas'), (os.path.join(RAIZ, 'build', 'python_portatil'), 'python_portatil'), (os.path.join(RAIZ, 'librerias'), 'librerias'), (os.path.join(RAIZ, 'ejemplos'), 'ejemplos'), (os.path.join(RAIZ, 'assets'), 'assets'), (os.path.join(RAIZ, 'manual'), 'manual')]
binaries = []
hiddenimports = []

a = Analysis(
    [os.path.join(RAIZ, 'instalador', 'instalador_gui.py')],
    pathex=[RAIZ, os.path.join(RAIZ, 'instalador')],
    binaries=binaries,
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=['PySide6'],
    noarchive=False,
    optimize=1,
)
pyz = PYZ(a.pure)
exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='InstaladorCodice',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=os.path.join(RAIZ, 'assets', 'icono.ico'),
    onefile=True,
)
