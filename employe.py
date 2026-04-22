class Employe:
    def __init__(self,nom,prenom,salaire):
        self.nom=nom
        self.prenom=prenom
        self.salaire=salaire
    def afficher_infos(self):
        print("nom: ",self.nom)
        print("prenom: ",self.prenom)
        print("salaire: ",self.salaire)
