import json
import os

FICHIER = "taches.json"
taches = []


def charger_taches():
    if os.path.exists(FICHIER):
        with open(FICHIER, "r", encoding="utf-8") as f:
            taches.extend(json.load(f))


def sauvegarder_taches():
    with open(FICHIER, "w", encoding="utf-8") as f:
        json.dump(taches, f, ensure_ascii=False)


def afficher_menu():
    print("\n=== Gestionnaire de tâches ===")
    print("1. Ajouter une tâche")
    print("2. Afficher les tâches")
    print("3. Terminer une tâche")
    print("0. Quitter")


def ajouter_tache():
    titre = input("Nom de la tâche : ")
    taches.append({"titre": titre, "terminee": False})
    sauvegarder_taches()
    print("Tâche ajoutée !")


def afficher_taches():
    if len(taches) == 0:
        print("Aucune tâche.")
    for numero, tache in enumerate(taches, start=1):
        etat = "[x]" if tache["terminee"] else "[ ]"
        print(numero, etat, tache["titre"])


def terminer_tache():
    afficher_taches()
    saisie = input("Numéro de la tâche terminée : ")
    if saisie.isdecimal() and 1 <= int(saisie) <= len(taches):
        taches[int(saisie) - 1]["terminee"] = True
        sauvegarder_taches()
        print("Tâche terminée !")
    else:
        print("Numéro invalide.")


def main():
    charger_taches()
    while True:
        afficher_menu()
        choix = input("Votre choix : ")
        if choix == "1":
            ajouter_tache()
        elif choix == "2":
            afficher_taches()
        elif choix == "3":
            terminer_tache()
        elif choix == "0":
            print("Au revoir !")
            break
        else:
            print("Choix invalide.")


main()