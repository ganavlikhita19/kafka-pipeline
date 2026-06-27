import psycopg2
import time
import os

def get_stats():
    conn = psycopg2.connect(
        host="localhost", port=5432,
        database="logsdb", user="admin", password="admin123"
    )
    cursor = conn.cursor()

    # Total logs
    cursor.execute("SELECT COUNT(*) FROM logs")
    total = cursor.fetchone()[0]

    # By level
    cursor.execute("SELECT level, COUNT(*) FROM logs GROUP BY level ORDER BY COUNT(*) DESC")
    by_level = cursor.fetchall()

    # By service
    cursor.execute("SELECT service, COUNT(*) FROM logs GROUP BY service ORDER BY COUNT(*) DESC")
    by_service = cursor.fetchall()

    # Alerts
    cursor.execute("SELECT COUNT(*) FROM alerts")
    alerts = cursor.fetchone()[0]

    # Error rate (last 20 logs)
    cursor.execute("SELECT level FROM logs ORDER BY id DESC LIMIT 20")
    recent = [row[0] for row in cursor.fetchall()]
    error_rate = (recent.count('ERROR') / len(recent) * 100) if recent else 0

    # Last 5 logs
    cursor.execute("SELECT timestamp, level, service FROM logs ORDER BY id DESC LIMIT 5")
    recent_logs = cursor.fetchall()

    cursor.close()
    conn.close()
    return total, by_level, by_service, alerts, error_rate, recent_logs

print("📊 Kafka Pipeline Dashboard — refreshes every 5 seconds")
print("Press Ctrl+C to stop\n")

while True:
    os.system('cls')  # clear screen on Windows

    total, by_level, by_service, alerts, error_rate, recent_logs = get_stats()

    print("=" * 50)
    print("       📊 KAFKA PIPELINE LIVE DASHBOARD")
    print("=" * 50)

    print(f"\n📦 Total Logs in DB: {total}")
    print(f"🚨 Total Alerts Triggered: {alerts}")
    print(f"📉 Error Rate (last 20): {error_rate:.1f}%")

    print("\n📈 Logs by Level:")
    for level, count in by_level:
        bar = "█" * (count // 2)
        print(f"   {level:<6} | {bar} {count}")

    print("\n🔧 Logs by Service:")
    for service, count in by_service:
        bar = "█" * (count // 3)
        print(f"   {service:<20} | {bar} {count}")

    print("\n🕐 Last 5 Logs:")
    for ts, level, service in recent_logs:
        icon = "🔴" if level == "ERROR" else "🟡" if level == "WARN" else "🟢"
        print(f"   {icon} [{ts}] {level:<5} | {service}")

    print("\n" + "=" * 50)
    print("Refreshing in 5 seconds...")

    time.sleep(5)