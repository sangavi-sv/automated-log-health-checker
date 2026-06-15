from datetime import datetime

def generate_html_report(stats, log_lines):

    log_content = "\n".join(log_lines[:100])

    report = f"""
    <html>
    <head>
        <title>Log Health Report</title>
    </head>

    <body>
        <h1>Linux Log Health Report</h1>

        <p>Generated: {datetime.now()}</p>

        <table border="1">
            <tr>
                <th>Category</th>
                <th>Count</th>
            </tr>

            <tr>
                <td>Errors</td>
                <td>{stats.get('ERROR',0)}</td>
            </tr>

            <tr>
                <td>Warnings</td>
                <td>{stats.get('WARNING',0)}</td>
            </tr>

            <tr>
                <td>Critical</td>
                <td>{stats.get('CRITICAL',0)}</td>
            </tr>
        </table>

        <h2>Detected Log Entries</h2>

        <pre>
{log_content}
        </pre>

    </body>
    </html>
    """

    with open("reports/log_health.html", "w") as file:
        file.write(report)
