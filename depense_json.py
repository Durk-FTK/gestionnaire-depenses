import json

try:
    with open("depenses.json", "r") as f:
        depenses = json.load(f)
except FileNotFoundError:
    depenses = []
except json.JSONDecodeError:
    depenses = []

while True:
    print("1.Ajouter")
    print("2.Afficher")
    print("3.Total")
    print("4.Quitter")

    choix = input("entrez votre choix : ")

    if choix== "1":
        prenom = input("entrez le nom : ")
        montant = float(input("entrez le montant:"))
        categorie = input("entrez la catégorie : ")
        depense = {"prenom": prenom , "montant" : montant, "categorie": categorie }
        depenses.append(depense)

    elif choix == "2":
        if len(depenses) == 0:
            print("Aucune dépense")
        else:
            for d in depenses:
                print(f"{d['prenom']}-{d['montant']}-{d['categorie']}")   

    elif choix == "3" :
        total = 0
        for d in depenses:
            total += d['montant']
        print(f"le total est : {total}")

    elif choix == "4" :
        with open("depenses.json", "w") as f:
            json.dump(depenses, f, indent=4)
        break 

    else:
        print("choix invalide") 
    