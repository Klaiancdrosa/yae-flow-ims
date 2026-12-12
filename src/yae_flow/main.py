from pathlib import Path
from loader import load_incidents
from engine import analyze_incidents

BASE_DIR = Path(__file__).resolve().parents[2]
FIXTURE_PATH = BASE_DIR / "tests" / "fixtures" / "valid_incidents.json"

def main():
    incidents = load_incidents(FIXTURE_PATH)

    selected_status = "open"

    filtered_incidents, total, matching_count = analyze_incidents(incidents, selected_status)
    print(f"YAE FLOW - IMS 0.1\n-------------------\nTotal incidents: {total}     \nOpen incidents: {matching_count} \n{filtered_incidents}\n-------------------\n")

if __name__ == "__main__":
    main()