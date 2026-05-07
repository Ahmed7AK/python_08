import sys
import os
import site


def main() -> None:
    if sys.prefix != sys.base_prefix:
        print("\nMATRIX STATUS: Welcome to the construct\n")

        print(f"Current Python: {sys.executable}")
        print(f"Virtual Environment: {os.path.basename(sys.prefix)}")
        print(f"Environment Path: {sys.prefix}")

        print("\nSUCCESS: You're in an isolated environment!\n"
              "Safe to install packages without affecting\n"
              "the global system.\n"
              )

        print(f"Package installation path:\n {site.getsitepackages()[0]}")
    else:
        print("\nMATRIX STATUS: You're still plugged in\n")

        print(f"Current Python: {sys.prefix}")
        print("Virtual Environment: None detected\n")

        print("WARNING: You're in the global environment!\n"
              "The machines can see everything you install.\n"
              )

        print("To enter the construct, run:")
        print("python -m venv matrix_env")
        print("source matrix_env/bin/activate # On Unix")
        print("matrix_env\\Scripts\\activate # On Windows")

        print("\nThen run this program again.")


if __name__ == "__main__":
    main()
