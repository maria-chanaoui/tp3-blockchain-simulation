# Simulation d'une chaîne de blocs reliés par des empreintes cryptographiques

- **Auteur :** CHANAOUI Maria
- **Formation :** Master Parcours d'Excellence en Finance Appliquée, option FinTech, FSJES Marrakech, Université Cadi Ayyad
- **Module :** Blockchain, TP3 (A. Elbasri)

## Question choisie

Pourquoi est-il pratiquement impossible de modifier une transaction déjà enregistrée dans une blockchain comme Bitcoin ?

## Démarche

J'ai écrit un petit programme Python (`simulation_blocs.py`) qui reproduit le principe de base de Bitcoin :

1. **Chaque bloc contient l'empreinte du bloc précédent.** L'empreinte est un SHA-256 calculé sur tout le contenu du bloc : index, date, transactions, nonce et empreinte précédente. Les blocs forment ainsi une chaîne.
2. **Preuve de travail.** Un bloc n'est accepté que si son empreinte commence par 4 zéros. Pour y arriver, le programme change le nonce des dizaines de milliers de fois, ce qui imite le travail des mineurs.
3. **Vérification.** Le programme contrôle, pour chaque bloc, que son contenu correspond toujours à son empreinte, que son lien vers le bloc précédent est intact et que la preuve de travail est respectée.
4. **Test de falsification.** Une transaction du bloc 1 passe de 0.5 à 50 tBTC, puis le fraudeur recalcule l'empreinte de ce bloc.

Les transactions sont fictives (tBTC de test). Aucune vraie cryptomonnaie n'est utilisée.

## Résultat obtenu

| Étape | Résultat de la vérification |
|---|---|
| Chaîne construite (4 blocs) | Chaîne valide |
| Transaction du bloc 1 modifiée | Échec : le contenu du bloc 1 ne correspond plus à son empreinte |
| Empreinte du bloc 1 recalculée | Échec : le bloc 2 pointe toujours vers l'ancienne empreinte, le lien est rompu |

**Conclusion :** modifier un seul bloc casse toute la suite de la chaîne. Pour réussir, un fraudeur devrait refaire la preuve de travail de ce bloc et de tous les blocs suivants, plus vite que l'ensemble du réseau. Sur Bitcoin, cela demanderait plus de la moitié de la puissance de calcul mondiale (attaque des 51 %). C'est ce qui rend l'historique des transactions fiable sans autorité centrale.

## Lancer le programme

Python 3 suffit, aucune installation n'est nécessaire :

```
python3 simulation_blocs.py
```

L'exécution prend environ 3 secondes à cause de la preuve de travail.

## Sources

- Nakamoto, S. (2008). *Bitcoin: A Peer-to-Peer Electronic Cash System*. https://bitcoin.org/bitcoin.pdf (sections 3 et 4 : horodatage et preuve de travail)
- Documentation Python, module `hashlib` : https://docs.python.org/3/library/hashlib.html
- Cours et TP de Blockchain, A. Elbasri, Master FinTech

## Outils utilisés

- Python 3 (bibliothèque standard : `hashlib`, `json`, `time`)
- GitHub et GitHub Desktop
- Assistant d'IA (Claude, Anthropic) : aide à la rédaction du code et du README. J'ai relu, exécuté et vérifié les résultats.
