import os
import platform
import sys


def main():
    print("=== Domain 1 Environment Verification ===")
    print(f"Python version     : {platform.python_version()}")
    print(f"Python executable  : {sys.executable}")
    print(f"Operating system   : {platform.system()} {platform.release()} ({platform.machine()})")
    print(f"Working directory  : {os.getcwd()}")

    # Check if Jupyter is installed (optional Week 1 activity)
    try:
        import jupyter  # noqa: F401
        print("Jupyter            : Installed")
    except ImportError:
        print("Jupyter            : Not installed yet (optional for Week 1)")


if __name__ == "__main__":
    main()
