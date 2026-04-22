class Gestionnaire(Emploiye):
    def __init__(self,nom,prenom,salaire,departement):
        super().__init__(nom,prenom,salaire)
        self.departement = departement
    def afficher_infos(self):
        print("Nom: ", self.nom)
        print("Prenom: ", self.prenom)
        print("Salaire: ", self.salaire)
        print("Departement: ", self.departement)
