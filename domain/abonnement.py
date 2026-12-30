from dataclasses import dataclass

@dataclass
class Abonnement: 
    id: int 
    naam: str 
    maandprijs: float 
    betaaldag: int 
    actief: int
    categorie_id: int