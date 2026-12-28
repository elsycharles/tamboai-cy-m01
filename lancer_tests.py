# Lance les tests de tous les exercices : python3 lancer_tests.py
import subprocess
import sys
from pathlib import Path

RACINE = Path(__file__).parent


def main():
    echecs = []
    for exercice in sorted(RACINE.glob("*/exercice-*")):
        nom = exercice.relative_to(RACINE).as_posix()
        print(f"\n{nom}", flush=True)
        commande = [sys.executable, "-m", "unittest", "discover", "-s", str(exercice)]
        if subprocess.run(commande).returncode != 0:
            echecs.append(nom)
    if echecs:
        sys.exit("\nTests en échec : " + ", ".join(echecs))
    print("\nTous les tests passent.")


if __name__ == "__main__":
    main()
