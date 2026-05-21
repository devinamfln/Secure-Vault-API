import hvac
import pymongo
import os

def get_database_client():
# 1 get vault location essential for docker
    vault_url = os.getenv("VAULT_ADDR", "http://localhost:8200")
    vault_token = os.getenv("VAULT_TOKEN", "my-root-token")
#2 Connect to Vault
    vault_client = hvac.Client(url=vault_url, token=vault_token)
#3 Request the dynamic MongoDB credntials
    db_credentials = vault_client.secrets.database.generate_credentials(nsme="app-role")
    username = db_credentials["data"]["username"]
    password = db_credentials["data"]["password"]
# connect to MongoDB Crentials
    mongo_host = os.getenv("MONGO_HOST", "localhost")
    mongo_url = f"mongodb://{username}:{password}@{mongo_host}:27017//admin"

    return pymongo.MongoClient(mongo_url)