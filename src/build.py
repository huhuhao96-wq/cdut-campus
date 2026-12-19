"""Build the OpenGL scene and optionally a three-scene Blender file."""
import argparse
from pathlib import Path
import shutil
import subprocess
import sys

HERE = Path(__file__).resolve().parent
OUT = HERE / "build"

def run(*cmd):
    print(">", " ".join(map(str, cmd)), flush=True)
    subprocess.run(cmd, cwd=OUT, check=True)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--blender", metavar="EXE", help="Blender 4.5 executable path or 'blender' from PATH")
    parser.add_argument("--verify", action="store_true", help="Verify camera paths and Blender assets")
    parser.add_argument("--custom", action="store_true", help="Use custom/ textures created by paint.py")
    args = parser.parse_args()
    OUT.mkdir(exist_ok=True)
    if args.blender:
        blender = shutil.which(args.blender)
        if not blender:
            parser.error("Blender executable not found")
        blender = Path(blender).resolve()
    for texture in ("title.png", "track.png"):
        shutil.copyfile((HERE / "custom" if args.custom else HERE) / texture, OUT / texture)
    for script in ["rooms.py", "flight.py", "campus.py"]:
        run(sys.executable, HERE / script)
    if args.blender:
        base = OUT / "base.blend"
        result = OUT / "CDUT-Yanhu-Gongtong.blend"
        def bake(source, *scripts):
            params = []
            for entry in scripts:
                params.extend(["-P", HERE / entry])
            run(blender, "-b", "--factory-startup", "--disable-autoexec", *source,
                "--python-exit-code", "1", *params)
        bake([], "blend.py")
        bake([base], "bundle.py")
        bake([base], "editions.py")
        if args.verify:
            bake([result], "verify.py", "check_editions.py")
    else:
        # The OpenGL renderer reads the same local-space coordinates without a Blender round trip.
        shutil.copyfile(OUT / "mesh.npz", OUT / "stage.npz")
    if args.verify:
        run(sys.executable, HERE / "clearance.py")
    print("Done:", OUT)

if __name__ == "__main__":
    main()
