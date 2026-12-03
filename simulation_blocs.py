"""
Simulation d'une chaîne de blocs reliés par des empreintes SHA-256.

Auteur : CHANAOUI Maria
Master Parcours d'Excellence en Finance Appliquée, option FinTech
TP3 Blockchain

Le programme :
1. crée un bloc de genèse puis 3 blocs de transactions fictives ;
2. calcule l'empreinte (hash) de chaque bloc avec une preuve de travail simple ;
3. vérifie que la chaîne est valide ;
4. modifie une transaction dans un bloc ancien et montre que la vérification échoue.

Aucune vraie cryptomonnaie n'est utilisée. Bibliothèque standard Python uniquement.
"""

import hashlib
import json
import time

DIFFICULTE = 4  # nombre de zéros exigés au début de l'empreinte


class Bloc:
    def __init__(self, index, transactions, empreinte_precedente):
        self.index = index
        self.horodatage = time.time()
        self.transactions = transactions
        self.empreinte_precedente = empreinte_precedente
        self.nonce = 0
        self.empreinte = self.calculer_empreinte()

    def calculer_empreinte(self):
        """Calcule le SHA-256 du contenu du bloc (y compris l'empreinte du bloc précédent)."""
        contenu = json.dumps(
            {
                "index": self.index,
                "horodatage": self.horodatage,
                "transactions": self.transactions,
                "empreinte_precedente": self.empreinte_precedente,
                "nonce": self.nonce,
            },
            sort_keys=True,
        )
        return hashlib.sha256(contenu.encode()).hexdigest()

    def miner(self, difficulte=DIFFICULTE):
        """Preuve de travail : on change le nonce jusqu'à obtenir une empreinte qui commence par des zéros."""
        cible = "0" * difficulte
        self.empreinte = self.calculer_empreinte()
        while not self.empreinte.startswith(cible):
            self.nonce += 1
            self.empreinte = self.calculer_empreinte()


class Chaine:
    def __init__(self):
        genese = Bloc(0, ["Bloc de genèse"], "0" * 64)
        genese.miner()
        self.blocs = [genese]

    def ajouter_bloc(self, transactions):
        bloc = Bloc(len(self.blocs), transactions, self.blocs[-1].empreinte)
        bloc.miner()
        self.blocs.append(bloc)

    def est_valide(self):
        """Renvoie (True, message) si la chaîne est intacte, sinon (False, raison)."""
        for i in range(1, len(self.blocs)):
            bloc = self.blocs[i]
            precedent = self.blocs[i - 1]
            if bloc.empreinte != bloc.calculer_empreinte():
                return False, f"Bloc {i} : son contenu ne correspond plus à son empreinte."
            if bloc.empreinte_precedente != precedent.empreinte:
                return False, f"Bloc {i} : le lien vers le bloc {i - 1} est rompu."
            if not bloc.empreinte.startswith("0" * DIFFICULTE):
                return False, f"Bloc {i} : la preuve de travail n'est pas respectée."
        return True, "Chaîne valide : chaque bloc pointe bien vers le précédent."

    def afficher(self):
        for b in self.blocs:
            print(f"Bloc {b.index}")
            print(f"  Transactions         : {b.transactions}")
            print(f"  Nonce                : {b.nonce}")
            print(f"  Empreinte précédente : {b.empreinte_precedente[:20]}...")
            print(f"  Empreinte            : {b.empreinte[:20]}...")


def main():
    chaine = Chaine()
    chaine.ajouter_bloc(["Alice envoie 0.5 tBTC à Bob"])
    chaine.ajouter_bloc(["Bob envoie 0.2 tBTC à Chloé", "Chloé envoie 0.1 tBTC à Alice"])
    chaine.ajouter_bloc(["Alice envoie 0.05 tBTC à David"])

    print("=== 1. Chaîne construite ===")
    chaine.afficher()
    print("\n=== 2. Vérification ===")
    print(chaine.est_valide()[1])

    print("\n=== 3. Falsification du bloc 1 ===")
    chaine.blocs[1].transactions = ["Alice envoie 50 tBTC à Bob"]
    print("Transaction du bloc 1 modifiée en : 'Alice envoie 50 tBTC à Bob'")
    print(chaine.est_valide()[1])

    print("\n=== 4. Le fraudeur recalcule l'empreinte du bloc 1 ===")
    chaine.blocs[1].miner()
    print(chaine.est_valide()[1])
    print("Pour réussir, il devrait recalculer tous les blocs suivants plus vite que le reste du réseau.")


if __name__ == "__main__":
    main()
