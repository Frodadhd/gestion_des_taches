taches = []

def ajouter_tache():
    tache = input("Donner une tâche : ")
    taches.append(tache)
    print("Tâche ajoutée avec succès !")

def afficher_taches():
    if len(taches) == 0:
        print("Aucune tâche disponible.")
    else:
        for i in range(len(taches)):
            print(i + 1, "-", taches[i])

def rechercher_tache():
    recherche = input("Donner le nom de la tâche à rechercher : ")

    trouve = False

    for tache in taches:
        if recherche.lower() in tache.lower():
            print("Tâche trouvée :", tache)
            trouve = True
    if trouve == False:
        print("Tâche introuvable.")
        mot_cle = input("Mot-clé à rechercher : ").lower()
        trouve = False
        for i, tache in enumerate(taches):
            if mot_cle in tache.lower():
                print(i + 1, "-", tache)
                trouve = True

    if not trouve:
        print("Aucune tâche trouvée.")
        

while True:
    print("\n===== GESTION DES TACHES =====")
    print("1. Ajouter une tâche")
    print("2. Afficher les tâches")
    print("3. Rechercher une tâche")
    print("0. Quitter")

    choix = input("Votre choix : ")

    if choix == "1":
        ajouter_tache()

    elif choix == "2":
        afficher_taches()

    elif choix == "3":
        rechercher_tache()

    elif choix == "0":
        print("Au revoir !")
        break

    else:
        print("Choix invalide.")