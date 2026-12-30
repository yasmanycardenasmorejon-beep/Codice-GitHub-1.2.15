# -*- mode: python ; coding: utf-8 -*-
# Generado por generar_specs.py -- no editar a mano.
import os

RAIZ = SPECPATH

datas = [(os.path.join(RAIZ, 'librerias'), 'librerias'), (os.path.join(RAIZ, 'ejemplos'), 'ejemplos'), (os.path.join(RAIZ, 'assets'), 'assets'), (os.path.join(RAIZ, 'extensiones', 'vscode-codice', 'release', 'codice-lenguaje-1.2.15.vsix'), 'extensiones/vscode-codice/release/codice-lenguaje-1.2.15.vsix')]
binaries = []
hiddenimports = ['interprete', 'interprete.nucleo', 'interprete.interprete', 'interprete.parser', 'interprete.lexer', 'interprete.entorno', 'interprete.valores', 'interprete.errores', 'interprete.sql', 'interprete.pdf', 'interprete.gui', 'interprete.qt', 'interprete.traduccion', 'PySide6.QtCore', 'PySide6.QtGui', 'PySide6.QtWidgets', 'PySide6.QtNetwork', 'PySide6.QtSql', 'PySide6.QtXml', 'PIL', 'PIL.Image', 'PIL.ImageTk']

a = Analysis(
    [os.path.join(RAIZ, 'ide', 'editor_codice.py')],
    pathex=[RAIZ],
    binaries=binaries,
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=['PySide6.QtWebEngineCore', 'PySide6.QtWebEngineWidgets', 'PySide6.QtWebEngineQuick', 'PySide6.Qt3DCore', 'PySide6.Qt3DRender', 'PySide6.Qt3DInput', 'PySide6.Qt3DLogic', 'PySide6.Qt3DAnimation', 'PySide6.Qt3DExtras', 'PySide6.QtQuick', 'PySide6.QtQuickWidgets', 'PySide6.QtQuick3D', 'PySide6.QtQml', 'PySide6.QtQmlCore', 'PySide6.QtCharts', 'PySide6.QtDataVisualization', 'PySide6.QtMultimedia', 'PySide6.QtMultimediaWidgets', 'PySide6.QtBluetooth', 'PySide6.QtNfc', 'PySide6.QtPositioning', 'PySide6.QtLocation', 'PySide6.QtSensors', 'PySide6.QtSerialPort', 'PySide6.QtSerialBus', 'PySide6.QtRemoteObjects', 'PySide6.QtScxml', 'PySide6.QtStateMachine', 'PySide6.QtTextToSpeech', 'PySide6.QtPdf', 'PySide6.QtPdfWidgets', 'PySide6.QtHttpServer', 'PySide6.QtWebSockets', 'PySide6.QtWebChannel', 'PySide6.QtNetworkAuth', 'PySide6.QtSpatialAudio', 'PySide6.QtGraphs', 'PySide6.QtDesigner', 'PySide6.QtHelp', 'PySide6.QtUiTools', 'PySide6.QtTest'],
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
    name='CodiceIDE',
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
