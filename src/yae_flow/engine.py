def count_incidents(incidents: list[dict]) -> tuple[int, int]:
    total_counter = 0
    open_counter = 0
    for incident in incidents:
        total_counter += 1
        if incident["status"] == "open":
            open_counter += 1
    return total_counter, open_counter


