def afficher_menu_principal():
    print("\n----- ORANGE MONEY -----")
    print("1. Consulter le solde")
    print("2. Acheter du crédit")
    print("3. Effectuer un transfert")
    print("4. Quitter")


def service_ussd():
    code_ussd = "#144#"
    saisie = input("Composez le code USSD : ")

    while saisie != code_ussd:
        print("Code USSD invalide")
        saisie = input("Composez le code USSD : ")

    print("Bienvenue sur Orange Money")

    choix = ""
    while choix != "4":
        afficher_menu_principal()
        choix = input("Choisissez une option : ")

        if choix == "1":
            print("Votre solde est de 10 000 FCFA")

        elif choix == "2":
            print("Achat de crédit")

        elif choix == "3":
            print("Transfert")

        elif choix == "4":
            print("Merci d'avoir utilisé Orange Money")

        else:
            print("Choix invalide, veuillez réessayer")

service_ussd()