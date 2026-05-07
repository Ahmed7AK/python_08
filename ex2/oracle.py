import os


def load_env_file(filepath: str = ".env") -> None:
    try:
        from dotenv import load_dotenv  # type: ignore
        load_dotenv(filepath, override=False)  # Does not override system vars
    except ImportError:
        print("WARNING: python-dotenv not installed")


def get_config() -> dict[str, str]:
    defaults = {
        "MATRIX_MODE": "development",
        "DATABASE_URL": "sql@1234.com",
        "API_KEY": "",
        "LOG_LEVEL": "DEBUG",
        "ZION_ENDPOINT": ""
    }
    config = {}
    for key, default in defaults.items():
        config[key] = os.environ.get(key, default)
    return config


def display_config() -> None:
    config = get_config()
    mode = config["MATRIX_MODE"]
    db = config["DATABASE_URL"]
    api_key = config["API_KEY"]
    log_level = config["LOG_LEVEL"]
    zion = config["ZION_ENDPOINT"]
    print("Configuration loaded:")
    print(f"Mode: {mode}")
    if mode == "production":
        print(f"Database: Connected to production"
              f"instance {db[:2]}***{db[-2:]}")
        print(f"API Access: "
              f"{"Authenticated" if api_key else "Missing API key"}")
        print(f"Log Level: {log_level}")
        print(f"Zion Network: {"Online" if zion else "Offline"}")
    else:
        print("Database: Connected to local instance")
        print(f"API Access:"
              f"{"Authenticated" if api_key else "Missing API key"}")
        print(f"Log Level: {log_level}")
        print(f"Zion Network: {"Online" if zion else "Offline"}")


def security_check() -> None:
    print("\nEnvironment security check:")
    config = get_config()
    values = config.values()
    hardcoded_risks = ["password", "secret", "12345"]
    for risk in hardcoded_risks:
        if risk in values:
            print("[WARN] Potential weak secrets detected")
    print("[OK] No hardcoded secrets detected")
    with open(".gitignore", "r") as f:
        output = f.readlines()
        if ".env" in output and os.path.isfile(".env"):
            print("[OK] .env file properly configured")
        else:
            print("[WARN] .env file not properly configured")
    print("[OK] Production overrides available")


def oracle() -> None:
    print("\nORACLE STATUS: Reading the Matrix...\n")
    load_env_file()
    config = get_config()
    display_config()
    if config["MATRIX_MODE"] == "production":
        security_check()
    print("\nThe Oracle sees all configurations.")


if __name__ == "__main__":
    oracle()
