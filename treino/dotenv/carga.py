import os
from dotenv import load_dotenv
load_dotenv()
senha = os.getenv("DB_PASSWORD", "SEM SENHA")
print(f"senha lida do .env: {senha}")
