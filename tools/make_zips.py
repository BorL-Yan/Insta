"""Build the downloadable archives in downloads/.

Usage:  python3 tools/make_zips.py

  final-exam-hy.zip  student pack, Armenian   (folder final-exam/)
  final-exam-ru.zip  student pack, Russian    (folder final-exam/)
  teacher-full.zip   everything for the teacher: README, RESOURCES, both packs, both solutions
"""
import os
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "downloads")


def add_tree(zf, src, arc_root):
    """Add folder src to the archive under the name arc_root."""
    for dirpath, dirnames, filenames in os.walk(src):
        dirnames.sort()
        for name in sorted(filenames):
            full = os.path.join(dirpath, name)
            rel = os.path.relpath(full, src)
            zf.write(full, os.path.join(arc_root, rel).replace(os.sep, "/"))


def make(name, parts):
    path = os.path.join(OUT, name)
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        for src, arc in parts:
            full = os.path.join(ROOT, src)
            if os.path.isdir(full):
                add_tree(zf, full, arc)
            else:
                zf.write(full, arc)
    print(f"{name}: {os.path.getsize(path) / 1024 / 1024:.1f} MB")


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    make("final-exam-hy.zip", [("final-exam", "final-exam")])
    make("final-exam-ru.zip", [("final-exam-ru", "final-exam")])
    make("teacher-full.zip", [
        ("README.md", "README.md"),
        ("RESOURCES.md", "RESOURCES.md"),
        ("final-exam", "final-exam"),
        ("final-exam-ru", "final-exam-ru"),
        ("solution", "solution"),
        ("solution-ru", "solution-ru"),
    ])
