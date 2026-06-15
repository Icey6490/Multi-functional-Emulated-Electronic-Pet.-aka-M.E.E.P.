# -*- mode: python ; coding: utf-8 -*-


a = Analysis(
    ['meep.py'],
    pathex=[],
    binaries=[],
    datas=[('meep.png', '.'), ('meep_yell.png', '.'), ('meep_floating.png', '.'), ('meep_book.png', '.'), ('meep_yell_book.png', '.'), ('meep.co.png', '.'), ('meep_sleep_1.png', '.'), ('meep_sleep_2.png', '.'), ('meep_sleep_3.png', '.'), ('meep_orbs_song.mp3', '.'), ('hide_and_seek_song.mp3', '.')],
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
    [],
    exclude_binaries=True,
    name='MeepPet',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name='MeepPet',
)
