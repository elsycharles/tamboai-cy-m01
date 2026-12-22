# Lance les tests de tous les exercices : python3 lancer_tests.py
import subprocess
import sys
from pathlib import Path


def main():
    echecs = []
    for exercice in sorted(Path(__file__).parent.glob("cy-m01/exercice-*")):
        print(f"\n{exercice.name}", flush=True)
        commande = [sys.executable, "-m", "unittest", "discover", "-s", str(exercice)]
        if subprocess.run(commande).returncode != 0:
            echecs.append(exercice.name)
    if echecs:
        sys.exit("\nTests en échec : " + ", ".join(echecs))
    print("\nTous les tests passent.")


if __name__ == "__main__":
    main()
