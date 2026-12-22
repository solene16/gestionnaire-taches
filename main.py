taches = []


def afficher_menu():
    print("\n=== Gestionnaire de tâches ===")
    print("1. Ajouter une tâche")
    print("2. Afficher les tâches")
    print("0. Quitter")


def ajouter_tache():
    titre = input("Nom de la tâche : ")
    taches.append({"titre": titre, "terminee": False})
    print("Tâche ajoutée !")


def afficher_taches():
    if len(taches) == 0:
        print("Aucune tâche.")
    for numero, tache in enumerate(taches, start=1):
        etat = "[x]" if tache["terminee"] else "[ ]"
        print(numero, etat, tache["titre"])


def main():
    while True:
        afficher_menu()
        choix = input("Votre choix : ")
        if choix == "1":
            ajouter_tache()
        elif choix == "2":
            afficher_taches()
        elif choix == "0":
            print("Au revoir !")
            break
        else:
            print("Choix invalide.")


main()