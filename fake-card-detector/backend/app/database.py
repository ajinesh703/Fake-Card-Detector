from motor.motor_asyncio import AsyncIOMotorClient
from app.config import settings

# client isn't actually opened until the first query goes out, so importing
# this file never blocks the app on a DB connection being available
client = AsyncIOMotorClient(settings.MONGO_URI)
db = client[settings.DB_NAME]

users_collection = db["users"]
scans_collection = db["scans"]


async def ping_db() -> bool:
    try:
        await client.admin.command("ping")
        return True
    except Exception:
        return False
