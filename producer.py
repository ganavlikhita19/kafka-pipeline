import time
import random
import json
from kafka import KafkaProducer

# Connect to Kafka
producer = KafkaProducer(
    bootstrap_servers='localhost:9092',
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

# Log levels to simulate
log_levels = ['INFO', 'INFO', 'INFO', 'WARN', 'ERROR']

services = ['auth-service', 'payment-service', 'user-service', 'order-service']

messages = {
    'INFO': 'Request processed successfully',
    'WARN': 'Response time is high',
    'ERROR': 'Connection timeout occurred'
}

print("🚀 Producer started... sending logs to Kafka")

while True:
    level = random.choice(log_levels)
    log = {
        'timestamp': time.strftime('%Y-%m-%d %H:%M:%S'),
        'level': level,
        'service': random.choice(services),
        'message': messages[level]
    }
    producer.send('app-logs', value=log)
    print(f"📤 Sent: {log}")
    time.sleep(1)