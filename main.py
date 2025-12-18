from domain.models.Room import Room, Reservation, TimeSlot, RoomSize, ReservationStatus
from datetime import datetime, timedelta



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