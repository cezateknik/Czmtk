# -*- mode: python ; coding: utf-8 -*-

from pathlib import Path
from importlib.metadata import distribution
from zipfile import ZipFile, ZIP_DEFLATED
import sys
import ssl
import shutil


project_dir = Path(SPECPATH)

datas = []

assets_dir = project_dir / "assets"
if assets_dir.exists():
    datas.append((str(assets_dir), "assets"))

for file_name in (
    "LICENSE",
    "README.md",
    "kullanim-kilavuzu.md",
):
    file_path = project_dir / file_name
    datas.append((str(file_path), "."))

# Keep the notices and source snapshot tied to this build.
work = Path(workpath)
work.mkdir(parents=True, exist_ok=True)
source = work / "CezaMatik-source.zip"
notices = work / "NOTICES.txt"
python_license = Path(sys.base_prefix) / "LICENSE.txt"
parts = [f"Python {sys.version} / {ssl.OPENSSL_VERSION}", python_license.read_text(encoding="utf-8")]
versions = [f"- Python {sys.version.split()[0]}", f"- {ssl.OPENSSL_VERSION}"]
requirements = (project_dir / "requirements.txt").read_text(encoding="utf-8-sig").splitlines()
for requirement in requirements + ["PyInstaller"]:
    name = requirement.partition("==")[0].strip()
    if not name or name.startswith("#"):
        continue
    package = distribution(name)
    version = package.version
    versions.append(f"- [{name} {version}](https://pypi.org/project/{name}/{version}/#files)")
    files = [f for f in package.files if f.name.lower().startswith(("license", "copying", "notice"))]
    if name == "PyQt5":
        files = [Path("PyQt5/__init__.py")]
    if not files:
        raise ValueError(f"Missing license: {name}")
    for item in files:
        parts.extend([f"{name} {version} / {item.name}", package.locate_file(item).read_text(encoding="utf-8")])
notices.write_text("\n\n".join(parts), encoding="utf-8")
third_party = work / "THIRD_PARTY.md"
third_party.write_text(
    "# Bu derlemede kullanılan sürümler\n\n" + "\n".join(versions)
    + "\n\n---\n\n**Referans derleme:** Aşağıdaki belge farklı sürümlere ait olabilir. "
    "Bu EXE için yukarıdaki sürüm listesi ve NOTICES.txt esas alınmalıdır.\n\n"
    + (project_dir / third_party.name).read_text(encoding="utf-8-sig"),
    encoding="utf-8",
)
datas.append((str(third_party), "."))
with ZipFile(source, "w", ZIP_DEFLATED) as archive:
    for pattern in ("main.py", "ui/*.py", "utils/*.py", "assets/*", "*.md", "LICENSE",
                    "requirements.txt", "CezaMatik.spec", ".gitignore"):
        for path in project_dir.glob(pattern):
            if path.is_file():
                archive.write(path, path.relative_to(project_dir))
    archive.write(notices, notices.name)
datas.extend([(str(source), "."), (str(notices), ".")])


a = Analysis(
    ["main.py"],
    pathex=[str(project_dir)],
    binaries=[],
    datas=datas,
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
    exclude_binaries=False,
    name="CezaMatik",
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
    icon=str(project_dir / "assets" / "logo.ico") if (project_dir / "assets" / "logo.ico").exists() else None,
)
shutil.copyfile(source, Path(DISTPATH) / source.name)
