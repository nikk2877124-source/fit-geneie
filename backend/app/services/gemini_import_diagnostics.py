import sys
import importlib


def try_import(name: str) -> None:
    try:
        mod = importlib.import_module(name)
        f = getattr(mod, "__file__", None)
        print(f"{name}: OK file={f}")
    except Exception as e:
        print(f"{name}: FAIL {type(e).__name__}: {e}")


if __name__ == "__main__":
    print("python_executable:", sys.executable)
    try_import("google_genai")
    try_import("google.genai")
