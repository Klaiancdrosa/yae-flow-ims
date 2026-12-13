SPACING_WIDTH = 50
DIVIDER_WIDTH = 50
SPACING = '=' * SPACING_WIDTH
DIVIDER = "\n" + '-' * DIVIDER_WIDTH + "\n"
TITLE_IMS = "YAE FLOW - IMS 0.1"
TITLE_INCIDENTS = "INCIDENTS DETAILS"


def display_summary(
    total: int,
    status: str,
    matching_count: int
) -> None:
    block = "\n".join([
        SPACING,
        TITLE_IMS.center(SPACING_WIDTH),
        SPACING,
        "",
        f"{'Total incidents:':<20} {total}",
        f"{'Selected status:':<20} {status.upper()}",
        f"{'Matching incidents:':<20} {matching_count}",
        "",
    ])
    print(block)

def display_incidents(incidents: list[dict]) -> None:
    if not incidents:
        print("No incidents to display.")
        return

    print(SPACING)
    print()
    print(TITLE_INCIDENTS.center(SPACING_WIDTH))
    print()
    print(SPACING)

    blocks: list[str] = []
    for incident in incidents:
        severity = str(incident.get("severity") or "").upper()
        status = str(incident.get("status") or "").upper()

        block = "\n".join([
            "",
            f"{'ID:':<10} {incident.get('id')}",
            f"{'Title:':<10} {incident.get('title')}",
            f"{'Severity:':<10} {severity}",
            f"{'Status:':<10} {status}",
            "",
        ])
        blocks.append(block)

    print(DIVIDER.join(blocks))
    print(SPACING)
