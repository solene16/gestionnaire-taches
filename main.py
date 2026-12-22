taches = []


def afficher_menu():
    print("\n=== Gestionnaire de tâches ===")
    print("1. Ajouter une tâche")
    print("0. Quitter")


def ajouter_tache():
    titre = input("Nom de la tâche : ")
    taches.append({"titre": titre, "terminee": False})
    print("Tâche ajoutée !")


def main():
    while True:
        afficher_menu()
        choix = input("Votre choix : ")
        if choix == "1":
            ajouter_tache()
        elif choix == "0":
            print("Au revoir !")
            break
        else:
            print("Choix invalide.")


main()