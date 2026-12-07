from pathlib import Path
from loader import load_incidents
from engine import count_incidents, filter_by_status

BASE_DIR = Path(__file__).resolve().parents[2]
FIXTURE_PATH = BASE_DIR / "tests" / "fixtures" / "valid_incidents.json"

def main():
    incidents = load_incidents(FIXTURE_PATH)


    total, open_count = count_incidents(incidents, "in_progress")
    print(f"YAE FLOW - IMS 0.1\n-------------------\nTotal incidents: {total}     \nOpen incidents: {open_count}")

    filter_incidents = filter_by_status(incidents, "in_progress")
    print(f"Filtered incidents: {filter_incidents}")

if __name__ == "__main__":
    main()