"""Simple runtime test for pan-os-python.

This script prints the `panos` package version, available submodules,
and attempts to import a common class to demonstrate runtime availability.
"""
import pkgutil
import panos


def main():
    print("panos package version:", getattr(panos, "__version__", "unknown"))

    # List top-level submodules in the panos package
    try:
        submods = [name for _, name, _ in pkgutil.iter_modules(panos.__path__)]
        print("panos submodules:", submods[:50])
    except Exception as e:
        print("Could not list submodules:", e)

    # Try importing a common submodule/class (may raise if not present)
    try:
        from panos.firewall import Firewall
        print("Imported Firewall class from panos.firewall")
    except Exception as e:
        print("Importing Firewall failed:", e)


if __name__ == "__main__":
    main()
