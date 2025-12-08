# -*- mode: python ; coding: utf-8 -*-


a = Analysis(
    ['Source\\main.py'],
    pathex=[],
    binaries=[],
    datas=[('Images', 'Images'), ('Music', 'Music'), ('Source', 'Source'), ('C:\\Users\\fowle\\AppData\\Local\\Programs\\Python\\Python313\\Lib\\site-packages\\py5\\jars', 'py5/jars'), ('C:\\Users\\fowle\\AppData\\Local\\Programs\\Python\\Python313\\Lib\\site-packages\\py5\\mixins', 'py5/mixins'), ('C:\\Users\\fowle\\AppData\\Local\\Programs\\Python\\Python313\\Lib\\site-packages\\py5\\natives', 'py5/natives'), ('C:\\Users\\fowle\\AppData\\Local\\Programs\\Python\\Python313\\Lib\\site-packages\\line_profiler', 'line_profiler')],
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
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
    name='main',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=True,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
