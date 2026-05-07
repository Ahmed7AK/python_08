import importlib.util


def check_dependency(name: str) -> tuple[bool, str]:
    spec = importlib.util.find_spec(name)
    if spec is None:
        return (False, "Not installed")
    try:
        module = importlib.import_module(name)
        version = module.__version__
        return (True, version)
    except ImportError:
        return (False, "Import failed")


def show_dependency_info() -> bool:
    packages = {
        "pandas": "Data manipulation ready",
        "numpy": "Numerical computation ready",
        "matplotlib": "Visualization ready"
    }
    print("Checking dependencies:")
    output = True
    for package, message in packages.items():
        result = check_dependency(package)
        if result[0]:
            print(f"[OK] {package} ({result[1]}) - {message}")
        else:
            print(f"[MISSING] {package} - {message}")
            output = False
    return output


def run_analysis() -> None:
    import numpy  # type: ignore
    import pandas  # type: ignore
    import matplotlib  # type: ignore
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt  # type: ignore

    print("\nAnalyzing Matrix data...")
    print("Processing 1000 data points...")

    rng = numpy.random.default_rng(42)
    df = pandas.DataFrame(
        {
            "timestamp": numpy.arange(1000),
            "signal": rng.normal(0, 1, 1000)
        }
    )

    print("Generating visualization...")
    plt.plot(df["timestamp"], df["signal"], linewidth=0.5, color="blue")
    plt.title("Matrix Signal Analysis")
    plt.savefig("matrix_analysis.png")
    plt.close()

    print("\nAnalysis complete!")
    print("Results saved to: matrix_analysis.png")


def loading() -> None:
    print("\nLOADING STATUS: Loading programs...\n")
    output = show_dependency_info()
    if output:
        run_analysis()
    else:
        print("\nTo install missing dependencies:\n")
        print(" Using pip:")
        print("  pip install -r requirements.txt\n")
        print(" Using Poetry:")
        print("  poetry install")
        print("  poetry run python loading.py")


if __name__ == "__main__":
    loading()
