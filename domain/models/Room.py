from dataclasses import dataclass, field
from datetime import datetime, timedelta
from enum import Enum
import uuid

class RoomSize(Enum):
    SMALL = 1
    MEDIUM = 2 
    LARGE = 3

@dataclass
class Room:
    """Class for keeping track of usable rooms"""
    capacity: int
    id: uuid.UUID = field(default_factory=uuid.uuid4)
    size: RoomSize = field(init=False)
    
    def __post_init__(self):
        if self.capacity <= 4:
            self.size = RoomSize.SMALL
        elif self.capacity <= 10:
            self.size = RoomSize.MEDIUM
        else:
            self.size = RoomSize.LARGE

    
@dataclass(frozen=True) #Pour appliquer l'immuabilité 
class TimeSlot:
    start_at: datetime
    end_at: datetime

    def __post_init__(self):
        """Check if a value object has a valide state"""
        if self.start_at >= self.end_at:
            raise ValueError("La date de début doit être antérieure à la date de fin")
        
        if (self.end_at - self.start_at) > timedelta(hours=2):
            raise ValueError("La réservation ne peut pas excéder 2 heures")
    
    @property
    def duration(self) -> timedelta:
        return self.end_at - self.start_at


class ReservationStatus(Enum):
    CONFIRMED = 1
    CANCELED = 2

@dataclass
class Reservation:
    room_id: uuid.UUID
    time: TimeSlot
    reservation_id: uuid.UUID = field(default_factory=uuid.uuid4)
    status: ReservationStatus = ReservationStatus.CONFIRMED

    
    def cancel_reservation(self):
        current_time = datetime.now()

        if self.time.start_at - current_time < timedelta(hours=24):
            raise ValueError("Impossible d'annuler moins de 24h avant la réservation")
        
        self.status = ReservationStatus.CANCELED

def test_code():
    print("### Début du test ###")

    my_room = Room(capacity=15)
    print(f"Salle crée : ID={my_room.id}, Taille={my_room.size.name}, Capacité={my_room.capacity}")
   
    debut = datetime(2025, 12, 25, 14, 00) 
    fin = datetime(2025, 12, 25, 16, 00)

    creneau = TimeSlot(start_at=debut, end_at=fin)
    print(f"Créneau crée : de {creneau.start_at} à {creneau.end_at}")

    my_reservation = Reservation(room_id=my_room.id, time=creneau)
    print(f"Réservation crée ! Statut actuel : {my_reservation.status.name}")

    print("### Tentative d'annulation ###")
    try:
        my_reservation.cancel_reservation()
        print(f"Succées ! Nouveau statut : {my_reservation.status.name}")
    except ValueError as e:
        print(f"Erreur lors de l'annulation : {e}")

if __name__ == "__main__":
    test_code()
    
  