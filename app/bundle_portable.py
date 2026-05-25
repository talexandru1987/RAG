from __future__ import annotations

import shutil
import subprocess
import sys
import zipfile
from pathlib import Path


APP_DIR = Path(__file__).resolve().parent
DIST_DIR = APP_DIR / "dist"
RUNTIME_CACHE_DIR = DIST_DIR / "_runtime_cache"
BUNDLE_NAME = "SolarBite_RAG_Portable"
BUNDLE_DIR = DIST_DIR / BUNDLE_NAME
ZIP_PATH = DIST_DIR / f"{BUNDLE_NAME}.zip"
PORTABLE_RUNTIME_DIR = "portable_python"

INCLUDE_FILES = [
    "app.py",
    "ingest.py",
    "requirements.txt",
    "sitecustomize.py",
    "setup_llm.py",
    "setup_llm.bat",
    "start_app.py",
    "start_app.bat",
    "START_HERE.txt",
    "llm_config.json",
]

INCLUDE_DIRS = [
    "rag_app",
    "chromadb",
    "chroma_db",
    "llama.cpp",
    "models",
    "documents",
]

EXCLUDE_NAMES = {
    "__pycache__",
    ".pytest_cache",
    "tests",
    "dist",
    "Dockerfile",
    "run.sh",
    "parsing.py",
    "verification.sh",
}


def main() -> None:
    if BUNDLE_DIR.exists():
        shutil.rmtree(BUNDLE_DIR)
    if ZIP_PATH.exists():
        ZIP_PATH.unlink()
    BUNDLE_DIR.mkdir(parents=True, exist_ok=True)

    for file_name in INCLUDE_FILES:
        source = APP_DIR / file_name
        if source.exists():
            shutil.copy2(source, BUNDLE_DIR / file_name)

    for dir_name in INCLUDE_DIRS:
        source = APP_DIR / dir_name
        target = BUNDLE_DIR / dir_name
        if source.exists():
            shutil.copytree(source, target, ignore=_ignore)
        else:
            target.mkdir(parents=True, exist_ok=True)

    _copy_portable_python_runtime()
    _write_bundle_readme()
    _zip_bundle()

    print(f"Portable bundle folder: {BUNDLE_DIR}")
    print(f"Portable bundle zip:    {ZIP_PATH}")
    print("Copy the zip or folder to the new Windows machine, unzip it, then double-click start_app.bat.")


def _ignore(_directory: str, names: list[str]) -> set[str]:
    return {name for name in names if name in EXCLUDE_NAMES or name.endswith(".pyc")}


def _copy_portable_python_runtime() -> None:
    runtime = _ensure_portable_python_runtime()
    shutil.copytree(runtime, BUNDLE_DIR / PORTABLE_RUNTIME_DIR, ignore=_runtime_ignore)


def _ensure_portable_python_runtime() -> Path:
    runtime_version = f"{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}"
    runtime = RUNTIME_CACHE_DIR / f"python-{runtime_version}-runtime"
    python_exe = runtime / "python.exe"
    marker = runtime / ".solarbite_runtime_ready"
    if python_exe.exists() and marker.exists():
        return runtime

    if runtime.exists():
        shutil.rmtree(runtime)
    runtime.mkdir(parents=True, exist_ok=True)

    RUNTIME_CACHE_DIR.mkdir(parents=True, exist_ok=True)

    print("Copying the local Python runtime into the portable bundle...")
    _copy_current_python_runtime(runtime)
    _run_runtime_command([str(runtime / "python.exe"), "-c", "import gradio, pypdf, docx"])
    marker.write_text("ready\n", encoding="utf-8")
    return runtime


def _copy_current_python_runtime(target: Path) -> None:
    source = Path(sys.base_prefix).resolve()
    if not (source / "python.exe").exists():
        raise RuntimeError(f"Could not find a copyable Python runtime at {source}")
    shutil.copytree(source, target, ignore=_runtime_ignore)


def _run_runtime_command(command: list[str]) -> None:
    subprocess.run(command, cwd=APP_DIR, check=True)


def _runtime_ignore(_directory: str, names: list[str]) -> set[str]:
    ignored = {"__pycache__", ".pytest_cache"}
    return {name for name in names if name in ignored or name.endswith(".pyc")}


def _write_bundle_readme() -> None:
    readme = BUNDLE_DIR / "README_START_HERE.txt"
    readme.write_text(
        "SolarBite Local RAG Portable Bundle\n"
        "===================================\n\n"
        "1. Unzip this folder on the target Windows machine.\n"
        "2. Double-click start_app.bat.\n"
        "3. Put approved PDF and .docx files in the documents folder, or use the folder selector in the app.\n"
        "4. Use Initialize / Re-index Documents before asking questions.\n\n"
        "This bundle includes portable Python, the required Python packages, the local llama.cpp runtime, and the GGUF model when they are present in the source app folder.\n"
        "No Python installation or package download is required on the target machine.\n",
        encoding="utf-8",
    )


def _zip_bundle() -> None:
    with zipfile.ZipFile(ZIP_PATH, "w", compression=zipfile.ZIP_STORED) as archive:
        for path in BUNDLE_DIR.rglob("*"):
            relative_path = path.relative_to(DIST_DIR)
            if path.is_dir():
                archive.write(path, relative_path)
            elif path.is_file():
                archive.write(path, relative_path)


if __name__ == "__main__":
    main()
