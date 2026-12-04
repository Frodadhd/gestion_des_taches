
taches = []

def ajouter_tache():
    tache = input("Donner une tâche : ")
    taches.append({"titre": tache, "terminee": False})
    print("Tâche ajoutée avec succès !")

def afficher_taches():
    if len(taches) == 0:
        print("Aucune tâche disponible.")
    else:
        for i, tache in enumerate(taches):
            if tache["terminee"]:
                etat = "Terminée"
            else:
                etat = "À faire"

            print(i + 1, "-", tache["titre"], "|", etat)

def rechercher_tache():
    recherche = input("Donner le nom de la tâche à rechercher : ")
    trouve = False

    for i, tache in enumerate(taches):
        if recherche.lower() in tache["titre"].lower():
            print(i + 1, "-", tache["titre"])
            trouve = True

    if not trouve:
        print("Tâche introuvable.")

def modifier_tache():
    afficher_taches()

    if len(taches) == 0:
        return

    try:
        numero = int(input("Numéro de la tâche à modifier : "))

        if 1 <= numero <= len(taches):
            nouveau_titre = input("Donner le nouveau titre : ")
            taches[numero - 1]["titre"] = nouveau_titre
            print("Tâche modifiée avec succès !")
        else:
            print("Numéro de tâche invalide.")

    except ValueError:
        print("Veuillez entrer un numéro valide.")

def supprimer_tache():
    afficher_taches()

    if len(taches) == 0:
        return

    try:
        numero = int(input("Numéro de la tâche à supprimer : "))

        if 1 <= numero <= len(taches):
            confirmation = input("Confirmer la suppression ? (oui/non) ")

            if confirmation.lower() == "oui":
                taches.pop(numero - 1)
                print("Tâche supprimée avec succès !")
            else:
                print("Suppression annulée.")
        else:
            print("Numéro de tâche invalide.")

    except ValueError:
        print("Veuillez entrer un numéro valide.")

def terminer_tache():
    afficher_taches()

    if len(taches) == 0:
        return

    try:
        numero = int(input("Numéro de la tâche à terminer : "))

        if 1 <= numero <= len(taches):
            taches[numero - 1]["terminee"] = True
            print("Tâche marquée comme terminée !")
        else:
            print("Numéro de tâche invalide.")

    except ValueError:
        print("Veuillez entrer un numéro valide.")


while True:
    print("\n===== GESTION DES TACHES =====")
    print("1. Ajouter une tâche")
    print("2. Afficher les tâches")
    print("3. Rechercher une tâche")
    print("4. Modifier une tâche")
    print("5. Supprimer une tâche")
    print("6. Marquer une tâche comme terminée")
    print("0. Quitter")

    choix = input("Votre choix : ")

    if choix == "1":
        ajouter_tache()

    elif choix == "2":
        afficher_taches()

    elif choix == "3":
        rechercher_tache()

    elif choix == "4":
        modifier_tache()

    elif choix == "5":
        supprimer_tache()

    elif choix == "6":
        terminer_tache()

    elif choix == "0":
        print("Au revoir !")
        break

    else:
        print("Choix invalide.")
