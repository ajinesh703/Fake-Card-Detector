from datetime import datetime
from bson import ObjectId


class UserModel:
    """thin wrapper around the dict we store in mongo, nothing fancy"""

    def __init__(self, name: str, email: str, hashed_password: str, _id: ObjectId = None, created_at: datetime = None):
        self.id = _id
        self.name = name
        self.email = email
        self.hashed_password = hashed_password
        self.created_at = created_at or datetime.utcnow()

    def to_doc(self) -> dict:
        return {
            "name": self.name,
            "email": self.email,
            "hashed_password": self.hashed_password,
            "created_at": self.created_at,
        }

    @staticmethod
    def from_doc(doc: dict) -> "UserModel":
        return UserModel(
            _id=doc.get("_id"),
            name=doc.get("name"),
            email=doc.get("email"),
            hashed_password=doc.get("hashed_password"),
            created_at=doc.get("created_at"),
        )
