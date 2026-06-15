from collections import Counter

LOG_FILE = "/logs/syslog"

KEYWORDS = {
    "ERROR": ["error", "failed", "failure"],
    "WARNING": ["warning"],
    "CRITICAL": ["critical", "panic", "fatal"]
}


def parse_logs():
    stats = Counter()
    matching_lines = []

    try:
        with open(LOG_FILE, "r", errors="ignore") as file:

            for line in file:

                lower_line = line.lower()

                for category, words in KEYWORDS.items():

                    if any(word in lower_line for word in words):

                        stats[category] += 1
                        matching_lines.append(line.strip())
                        break

        return stats, matching_lines

    except FileNotFoundError:
        print("Log file not found.")
        return Counter(), []
