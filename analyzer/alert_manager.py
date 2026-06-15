ERROR_THRESHOLD = 20
CRITICAL_THRESHOLD = 5


def check_alerts(stats):

    alerts = []

    if stats.get("ERROR", 0) > ERROR_THRESHOLD:
        alerts.append(
            f"High Error Count Detected: {stats['ERROR']}"
        )

    if stats.get("CRITICAL", 0) > CRITICAL_THRESHOLD:
        alerts.append(
            f"Critical Issues Detected: {stats['CRITICAL']}"
        )

    return alerts
