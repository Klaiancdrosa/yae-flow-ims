from pathlib import Path
from loader import load_incidents
from engine import analyze_incidents
from reporter import display_incidents, display_summary

BASE_DIR = Path(__file__).resolve().parents[2]
FIXTURE_PATH = BASE_DIR / "tests" / "fixtures" / "valid_incidents.json"

def main():
    incidents = load_incidents(FIXTURE_PATH)

    selected_status = "open"

    filtered_incidents, total, matching_count = analyze_incidents(incidents, selected_status)
    display_summary(total, selected_status, matching_count)
    display_incidents(filtered_incidents)

if __name__ == "__main__":
    main()