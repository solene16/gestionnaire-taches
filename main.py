def afficher_menu():
    print("\n=== Gestionnaire de tâches ===")
    print("0. Quitter")


def main():
    while True:
        afficher_menu()
        choix = input("Votre choix : ")
        if choix == "0":
            print("Au revoir !")
            break
        else:
            print("Choix invalide.")


main()