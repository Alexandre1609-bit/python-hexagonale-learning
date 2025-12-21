from datetime import datetime

from domain.models.Room import Room
from infrastructure.repositories.in_memory_room_repository import InMemoryRoomRepository
from application.use_cases.book_room_use_case import BookRoomUseCase

def main():
    print("### Démarrage de l'application ###")

    repo = InMemoryRoomRepository()

    room_1 = Room(capacity=10)
    repo.save(room_1) 
    print(f"[Infra] Salle {room_1.id} sauvegardée en base.")

    book_use_case = BookRoomUseCase(room_repository=repo)


    print("\n--- Demande de réservation ---")
    
    debut = datetime(2025, 12, 25, 10, 0)
    fin = datetime(2025, 12, 25, 12, 0)

    try:
        # On lance le Use Case 
        # On ne manipule plus 'Reservation' ici, on laisse le Use Case faire.
        reservation = book_use_case.execute(room_id=room_1.id, start=debut, end=fin)
        
        print(f"Succès ! Réservation confirmée.")
        print(f"Détails : {reservation}")
        
    except Exception as e:
        print(f"Erreur : {e}")

if __name__ == "__main__":
    main()