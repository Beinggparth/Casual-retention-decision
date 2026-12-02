"""Step 1 check: can every required library be imported?"""
import importlib
import sys

PACKAGES = ["pandas", "numpy", "sklearn", "econml", "matplotlib.pyplot", "seaborn", "scipy"]

failed = []
for name in PACKAGES:
    try:
        mod = importlib.import_module(name)
        print(f"OK    {name:20s} {getattr(mod, '__version__', '')}")
    except Exception as exc:  # noqa: BLE001
        failed.append(name)
        print(f"FAIL  {name:20s} {exc}")

if failed:
    print(f"\nMissing/broken: {failed}. Run: pip install -r requirements.txt")
    sys.exit(1)
print("\nAll libraries imported successfully.")
