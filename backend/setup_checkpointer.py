import os
from dotenv import load_dotenv
from langgraph.checkpoint.postgres import PostgresSaver

# .env se DATABASE_URL load karo
load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

# PostgreSQL Checkpointer initialize karo
#Database connection string ke through connection setup karta hai(from_conn_string)
with PostgresSaver.from_conn_string(DATABASE_URL) as checkpointer:

    # Required checkpoint tables create karo
    checkpointer.setup()

    print("PostgreSQL Checkpointer tables created successfully!")