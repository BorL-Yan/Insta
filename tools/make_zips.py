"""Build the downloadable archives in downloads/.

Usage:  python3 tools/make_zips.py

  exam-1-hy.zip     exam 1 «Ճամփա», student pack, Armenian   (folder final-exam/)
  exam-1-ru.zip     exam 1 «Чампа», student pack, Russian    (folder final-exam/)
  exam-2-hy.zip     exam 2 «Այգի», student pack, Armenian    (folder final-exam/)
  exam-2-ru.zip     exam 2 «Айги», student pack, Russian     (folder final-exam/)
  teacher-full.zip  everything for the teacher: READMEs, RESOURCES, all packs and solutions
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
    teacher = [("README.md", "README.md"), ("RESOURCES.md", "RESOURCES.md")]
    for exam in ("exam-1", "exam-2"):
        make(f"{exam}-hy.zip", [(f"{exam}/final-exam", "final-exam")])
        make(f"{exam}-ru.zip", [(f"{exam}/final-exam-ru", "final-exam")])
        teacher.append((exam, exam))
    make("teacher-full.zip", teacher)
