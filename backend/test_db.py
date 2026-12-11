import os
import psycopg
from dotenv import load_dotenv

# .env file se database URL load karo
load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

# Database connection test
#psycopg.connect() → Python ko PostgreSQL se connect karta hai.
#DATABASE_URL → Neon database ka connection address hai.
with psycopg.connect(DATABASE_URL) as conn:
    #conn.cursor() → Database ke saath interaction karne ke liye cursor create karta hai.
    with conn.cursor() as cur:
        #SELECT 1 ek simple SQL query hai jo database se number 1 return karne ko kehti hai.
        cur.execute("SELECT 1")
        #fetchone() → Query ke result ki ek row fetch karta hai.
        result = cur.fetchone()

        print("Database connected successfully!")
        print("Test result:", result)