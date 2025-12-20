from abc import ABC, abstractmethod
import uuid
from domain.models.Room import Room

class RoomRepository(ABC):

    @abstractmethod
    def save(self, room: Room) -> None:
        """Save a room"""
        pass
    

    @abstractmethod
    def get_by_id(self, room_id: uuid.UUID) -> Room:
        """Retrieve a room by its unique ID"""
        pass
        