def count_incidents(incidents: list[dict], status: str) -> tuple[int, int]:
    total_counter = 0
    status_counter = 0
    for incident in incidents:
        total_counter += 1
        if incident["status"] == status:
            status_counter += 1
    return total_counter, status_counter

def filter_by_status(incidents: list[dict], status: str) -> list[dict]:
    return [incident for incident in incidents if incident["status"] == status]
