# -*- mode: python ; coding: utf-8 -*-


a = Analysis(
    ['Wt.py'],
    pathex=[],
    binaries=[],
    datas=[('bg2.jpg', '.'), ('logo.png', '.'), ('Rect1.png', '.'), ('rect2.png', '.'), ('rect2cpy.png', '.'), ('R3.png', '.'), ('wth.png', '.'), ('schlogo.png', '.')],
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
    name='Wt',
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
