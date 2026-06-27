import json
import psycopg2
from collections import deque
from kafka import KafkaConsumer

# Connect to PostgreSQL
conn = psycopg2.connect(
    host="localhost",
    port=5432,
    database="logsdb",
    user="admin",
    password="admin123"
)
cursor = conn.cursor()

# Connect to Kafka
consumer = KafkaConsumer(
    'app-logs',
    bootstrap_servers='localhost:9092',
    auto_offset_reset='latest',
    value_deserializer=lambda v: json.loads(v.decode('utf-8'))
)

window = deque(maxlen=10)
error_threshold = 4
alert_sent = False

print("👂 Consumer started — saving logs to PostgreSQL")
print("-" * 60)

for message in consumer:
    log = message.value
    level = log['level']
    service = log['service']
    timestamp = log['timestamp']
    msg = log['message']

    # Save every log to DB
    cursor.execute(
        "INSERT INTO logs (timestamp, level, service, message) VALUES (%s, %s, %s, %s)",
        (timestamp, level, service, msg)
    )
    conn.commit()

    # Print to terminal
    if level == 'ERROR':
        print(f"🔴 [{timestamp}] {level} | {service}")
    elif level == 'WARN':
        print(f"🟡 [{timestamp}] {level} | {service}")
    else:
        print(f"🟢 [{timestamp}] {level} | {service}")

    # Alert system
    window.append(level)
    error_count = window.count('ERROR')

    if error_count >= error_threshold and not alert_sent:
        print(f"\n🚨 ALERT! {error_count} errors in last {len(window)} messages!")
        print(f"   ⚠️  System may be under stress!\n")
        cursor.execute(
            "INSERT INTO alerts (timestamp, error_count, window_size) VALUES (%s, %s, %s)",
            (timestamp, error_count, len(window))
        )
        conn.commit()
        alert_sent = True
    elif error_count < error_threshold:
        alert_sent = False