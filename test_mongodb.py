from pymongo import MongoClient
from urllib.parse import quote_plus

# Replace with your actual MongoDB credentials
username = "prathmkapde17_db_user"
password = "Prathm@17"   # <-- special characters here

# Encode them safely
username = quote_plus(username)
password = quote_plus(password)

# Build the connection string
uri = f"mongodb+srv://{username}:{password}@cluster0.5nvvujv.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0"

# Create a new client
client = MongoClient(uri)

try:
    client.admin.command("ping")
    print("Pinged your deployment. You successfully connected to MongoDB!")
except Exception as e:
    print("Error:", e)
finally:
    client.close()
