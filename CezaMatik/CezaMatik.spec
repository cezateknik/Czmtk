# -*- mode: python ; coding: utf-8 -*-
from pathlib import Path
from PyInstaller.utils.hooks import check_requirement

root = Path(SPECPATH)
for dependency in ("PyQt5", "requests"):
    if not check_requirement(dependency):
        raise SystemExit(f"Eksik bağımlılık. Çalıştırın: python -m pip install {dependency}")

a = Analysis(
    [str(root / "main.py")],
    pathex=[str(root)],
    datas=[
        (str(root / "assets"), "assets"),
        (str(root / "LICENSE"), "."),
        (str(root / "THIRD_PARTY.md"), "."),
        (str(root / "kullanim-kilavuzu.md"), "."),
    ],
)

pyz = PYZ(a.pure)
exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name="CezaMatik",
    icon=str(root / "assets" / "logo.ico"),
    console=False,
    upx=False,
)
