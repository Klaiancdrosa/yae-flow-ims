def filter_by_status(incidents: list[dict], status: str) -> list[dict]:
    return [incident for incident in incidents if incident["status"] == status]


def analyze_incidents(incidents: list[dict], status: str) -> tuple[list[dict], int, int]:
    filtered_incidents = filter_by_status(incidents, status)
    return filtered_incidents, len(incidents), len(filtered_incidents)
