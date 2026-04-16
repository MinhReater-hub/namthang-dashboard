from pathlib import Path
import runpy

BASE_DIR = Path(__file__).resolve().parent
SCRIPT_PATH = BASE_DIR / "sql_output_data_5_vehicle.py"

if not SCRIPT_PATH.exists():
    raise FileNotFoundError(f"Khong tim thay file nguon du lieu: {SCRIPT_PATH}")

print(f"[REFRESH] Bat dau cap nhat du lieu tu: {SCRIPT_PATH.name}")
runpy.run_path(str(SCRIPT_PATH), run_name="__main__")
print("[REFRESH] Hoan tat cap nhat du lieu")
