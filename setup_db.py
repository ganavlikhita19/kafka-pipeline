import psycopg2

conn = psycopg2.connect(
    host="localhost",
    port=5432,
    database="logsdb",
    user="admin",
    password="admin123"
)

cursor = conn.cursor()

# Create logs table
cursor.execute("""
    CREATE TABLE IF NOT EXISTS logs (
        id SERIAL PRIMARY KEY,
        timestamp VARCHAR(30),
        level VARCHAR(10),
        service VARCHAR(50),
        message TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
""")

# Create alerts table
cursor.execute("""
    CREATE TABLE IF NOT EXISTS alerts (
        id SERIAL PRIMARY KEY,
        timestamp VARCHAR(30),
        error_count INT,
        window_size INT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
""")

conn.commit()
cursor.close()
conn.close()

print("✅ Database tables created successfully!")