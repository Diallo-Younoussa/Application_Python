"""
Mon programme devra pouvoir :
Ajouter un produit
Afficher les produits
Modifier quantité
Supprimer produit
Sauvegarder dans un fichier

""" 

# ==================================================
        #   NINJA
# ==================================================

print ("welcome")
stock=[]
def supprimer():
    parcourir()
    n=int(input("quel est le numero du produit que vous souhaiter modifier : "))
    if 0 <= n < len(stock):
        del stock[n]
        print("produit supprimer !")
    else:
        print("numero invalide")
    
def modifier():
    parcourir()
    n=int(input("quel est le numero du produit que vous souhaiter modifier : "))
    if 0 <= n < len(stock):
        stock[n]["prix"]= int(input("veuillez entrer le prix du produit : "))
        stock[n]["quantite"]=int(input("veuillez entrer la quantite du produit : "))
        print("produit modifier !")
    else:
        print("numero invalide !")

def parcourir():
    if len(stock) == 0:
         print("Le stock est vide.")
    else:
        for i, produit in enumerate (stock):
            print(i, "-->", produit)

def ajout():
    produit={
    "nom": input("Veuillez entrer le nom du produit : "),
    "prix": int(input("veuillez entrer le prix du produit : ")),
    "quantite":int(input("veuillez entrer la quantite du produit : "))
}
    stock.append(produit)
    print("produit ajoute avec succes !")

def menu():
    options = [
        "Ajouter un produit",
        "Afficher les produits",
        "Modifier la quantité",
        "Supprimer le produit",
        "Quitter"
    ]
    for i, option in enumerate(options, 1):
        print(f"{i}.{option}")

 # affichage du menu

while True:
    menu()    
     # demande du choix a l utilisateur 
    choix=int(input("Bonjour, que desirez vous aujourdhui ? "))
    
    if choix== 1:
        ajout()

    elif choix== 2:
        parcourir()
    
    elif choix== 3:
        modifier()
    
    elif  choix== 4:
        supprimer()

    elif choix==5:
        print("au revoir !")
        break
         
    else :
        print("veuillez bien choisir l option de 1 a 4")


# ==================================================
        #   NINJA
# ==================================================
