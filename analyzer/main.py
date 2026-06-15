from parser import parse_logs
from report_generator import generate_html_report
from alert_manager import check_alerts

stats, log_lines = parse_logs()

generate_html_report(stats, log_lines)

alerts = check_alerts(stats)

print("\n===== LOG HEALTH REPORT =====")

print(stats)

if alerts:

    print("\nALERTS")

    for alert in alerts:
        print(alert)

else:
    print("\nSystem Healthy")
