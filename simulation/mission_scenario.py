from datetime import datetime
from pathlib import Path


class MissionLogger:
    """
    Records important events during CubeSat-X mission simulation.
    """

    def __init__(self, log_file="data/mission_events.log"):
        self.log_file = Path(log_file)

        # Automatically create the parent folder if needed
        self.log_file.parent.mkdir(parents=True, exist_ok=True)

    def log_event(self, event_type, description):

        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        log_entry = (
            f"[{timestamp}] [{event_type}] {description}\n"
        )

        with self.log_file.open("a", encoding="utf-8") as file:
            file.write(log_entry)

        print(log_entry.strip())

    def read_events(self):

        if not self.log_file.exists():
            return "No mission events recorded yet."

        return self.log_file.read_text(encoding="utf-8")