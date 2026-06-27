import psycopg2

conn = psycopg2.connect(
    host="localhost",
    port=5432,
    database="logsdb",
    user="admin",
    password="admin123"
)
cursor = conn.cursor()

# Total logs saved
cursor.execute("SELECT COUNT(*) FROM logs")
total = cursor.fetchone()[0]
print(f"📊 Total logs saved: {total}")

# Count by level
cursor.execute("SELECT level, COUNT(*) FROM logs GROUP BY level ORDER BY COUNT(*) DESC")
print("\n📈 Logs by level:")
for row in cursor.fetchall():
    print(f"   {row[0]}: {row[1]}")

# Count by service
cursor.execute("SELECT service, COUNT(*) FROM logs GROUP BY service ORDER BY COUNT(*) DESC")
print("\n🔧 Logs by service:")
for row in cursor.fetchall():
    print(f"   {row[0]}: {row[1]}")

# Total alerts triggered
cursor.execute("SELECT COUNT(*) FROM alerts")
alerts = cursor.fetchone()[0]
print(f"\n🚨 Total alerts triggered: {alerts}")

# Last 5 logs
cursor.execute("SELECT timestamp, level, service FROM logs ORDER BY id DESC LIMIT 5")
print("\n🕐 Last 5 logs:")
for row in cursor.fetchall():
    print(f"   [{row[0]}] {row[1]} | {row[2]}")

cursor.close()
conn.close()