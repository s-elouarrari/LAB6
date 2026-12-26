from dataclasses import dataclass, asdict, replace
import json


@dataclass(frozen=True, slots=True)
class Livre:
    """Représente un livre immuable, comparable par prix et sérialisable en JSON."""
    titre: str
    auteur: str
    annee: int
    prix: float

    def to_json(self) -> str:
        """Sérialise l'objet Livre en chaîne JSON."""
        return json.dumps(asdict(self), ensure_ascii=False)

    def promo(self, prix_reduit: float) -> "Livre":
        """Retourne un nouveau Livre avec le prix modifié sans altérer l'original."""
        if prix_reduit < 0:
            raise ValueError("Le prix réduit ne peut pas être négatif.")
        return replace(self, prix=prix_reduit)

    @classmethod
    def from_json(cls, data_json: str) -> "Livre":
        """Reconstitue un objet Livre à partir d'une chaîne JSON."""
        donnees = json.loads(data_json)
        return cls(**donnees)

    def __lt__(self, other: "Livre") -> bool:
        """Compare deux livres selon leur prix (ordre croissant)."""
        if not isinstance(other, Livre):
            return NotImplemented
        return self.prix < other.prix


if __name__ == "__main__":
    # Exemple de base
    livre = Livre("1984", "George Orwell", 1949, 9.90)
    print(livre.to_json())

    # Test extension 1 : promo
    livre_promo = livre.promo(6.50)
    print("Promo :", livre_promo.to_json())
    print("Original inchangé :", livre.to_json())

    # Test extension 2 : chargement depuis JSON
    chaine = '{"titre": "Le Petit Prince", "auteur": "Antoine de Saint-Exupéry", "annee": 1943, "prix": 7.20}'
    livre2 = Livre.from_json(chaine)
    print("Chargé depuis JSON :", livre2)

    # Test extension 3 : comparaison par prix (ordre croissant)
    catalogue = [livre, livre2, livre_promo]
    print("Trié par prix :", sorted(catalogue))