# -*- mode: python ; coding: utf-8 -*-
# Generado por generar_specs.py -- no editar a mano.
import os

RAIZ = SPECPATH

datas = []
binaries = []
hiddenimports = []
from PyInstaller.utils.hooks import collect_all
_d, _b, _h = collect_all('PyInstaller')
datas = datas + _d
binaries = _b
hiddenimports = hiddenimports + _h

a = Analysis(
    [os.path.join(RAIZ, 'ide', 'compilador_ayudante.py')],
    pathex=[RAIZ, os.path.join(RAIZ, 'ide')],
    binaries=binaries,
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=['PySide6', 'tkinter', 'reportlab', 'PIL'],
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
    name='CompiladorCodice',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=True,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=os.path.join(RAIZ, 'assets', 'icono.ico'),
    onefile=True,
)
