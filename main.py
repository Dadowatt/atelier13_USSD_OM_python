def afficher_menu_principal():
    print("\n----- ORANGE MONEY -----")
    print("1. Consulter le solde")
    print("2. Acheter du crédit")
    print("3. Effectuer un transfert")
    print("4. Quitter")



def consulter_solde(solde):
    print(f"Votre solde est de {solde} FCFA")

def acheter_credit(solde):
    montant = input("Entrez le montant du crédit : ")

    if not montant.isdigit():
        print("Montant invalide")
        return solde

    montant = int(montant)

    if montant <= 0:
        print("Le montant doit être positif")
    elif montant > solde:
        print("Solde insuffisant")
    else:
        solde -= montant
        print(f"Achat effectué. Nouveau solde : {solde}")
    return solde

def effectuer_transfert(solde):
    numero = input("Entrez le numéro du destinataire : ")
    if not numero.isdigit() or len(numero) != 9:
        print("Numéro incorrect! veuillez entrer un numéro à 9 chiffres")
        return solde
    montant = input("Entrez le montant à transférer : ")
    if not montant.isdigit():
        print("Montant invalide")
        return solde
    montant = int(montant)
    if montant <= 0:
        print("Le montant doit être positif")
    elif montant > solde:
        print("Solde insuffisant")
    else:
        solde -= montant
        print(f"Transfert effectué vers {numero}")
        print(f"Nouveau solde : {solde}")
    return solde

def service_ussd():
    code_ussd = "#144#"
    saisie = input("Composez le code USSD : ")

    while saisie != code_ussd:
        print("Code USSD invalide")
        saisie = input("Composez le code USSD : ")

    solde = 10000
    print("Bienvenue sur Orange Money")

    choix = ""
    while choix != "4":
        afficher_menu_principal()
        choix = input("Choisissez une option : ")

        if choix == "1":
            consulter_solde(solde)

        elif choix == "2":
            solde = acheter_credit(solde)

        elif choix == "3":
            solde = effectuer_transfert(solde)

        elif choix == "4":
            print("Merci d'avoir utilisé Orange Money")

        else:
            print("Choix invalide")

service_ussd()