# -*- mode: python ; coding: utf-8 -*-
# Generado por generar_specs.py -- no editar a mano.
import os

RAIZ = SPECPATH

datas = [(os.path.join(RAIZ, 'assets'), 'assets')]
binaries = []
hiddenimports = []

a = Analysis(
    [os.path.join(RAIZ, 'instalador', 'desinstalador_gui.py')],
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
    name='DesinstaladorCodice',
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
