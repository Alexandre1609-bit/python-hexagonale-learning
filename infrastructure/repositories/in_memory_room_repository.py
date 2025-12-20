import uuid
from domain.models.Room import Room
from domain.ports.room_repository import RoomRepository



class InMemoryRoomRepository(RoomRepository):
   
    def __init__(self):
        self.rooms = {}

    def save(self, room:Room) -> None:
        self.rooms[room.id] = room

    def get_by_id(self, room_id: uuid.UUID) -> Room:
        if room_id not in self.rooms:
            raise ValueError(f"Room with id {room_id} not found")
        return self.rooms[room_id]

