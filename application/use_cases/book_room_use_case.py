import uuid
from datetime import datetime

from domain.models.Room import Room, Reservation, TimeSlot
from domain.ports.room_repository import RoomRepository

class BookRoomUseCase:
    
    def __init__(self, room_repository: RoomRepository):
        self.room_repository = room_repository

    def execute(self, room_id: uuid.UUID, start: datetime, end: datetime) -> Reservation:

        room = self.room_repository.get_by_id(room_id)
        creneau = TimeSlot(start_at=start, end_at=end)
        reservation = Reservation(room_id=room.id, time=creneau)
        return reservation