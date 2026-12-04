#Fenetre

import tkinter as tk
from tkinter import ttk
from algo import algorithmes
from tkinter import messagebox

class Jeu:
    def __init__(self):
        self.__fenetre = tk.Tk()

        self.__fenetre.title("Ataxx - Arcade Edition")
        self.__fenetre.geometry("1000x750")
        self.__fenetre.configure(bg="#090B16")
        self.__fenetre.resizable(False, False)
        self.__configuration = tk.StringVar(value="Classique")
        self.__taille_case = tk.IntVar(value=60)
        self.__joueur = 1
        self.__score_j1 = tk.StringVar(value="02")
        self.__score_j2 = tk.StringVar(value="02")
        self.__algo = algorithmes()
        self.__selection = None
        self.__deplacements = []
        self.__menu = tk.Frame(
            self.__fenetre,
            bg="#090B16"
        )

        self.__menu.pack(fill="both", expand=True)

        titre = tk.Label(
            self.__menu,
            text="ATAXX",
            font=("Terminal", 60, "bold"),
            fg="#55DDFF",
            bg="#090B16"
        )
        sous_titre = tk.Label(
            self.__menu,
            text="ARCADE EDITION",
            font=("Terminal", 30, "bold"),
            fg="white",
            bg="#090B16"
        )

        titre.pack(pady=(50, 0))
        sous_titre.pack(pady=(0, 50))

        self.__menu.pack(fill="both", expand=True)

        # Boutons
        bouton_jouer = tk.Button(
            self.__menu,
            text="JOUER",
            font=("Terminal", 20, "bold"),
            bg="#151C2D",
            fg="#55DDFF",
            width=15,
            height=2,
        command = self.afficher_jeu
        )

        bouton_options = tk.Button(
            self.__menu,
            text="PARAMÈTRES",
            font=("Terminal", 20, "bold"),
            bg="#151C2D",
            fg="#55DDFF",
            width=15,
            height=2,
        command = self.afficher_parametres
        )

        bouton_regles = tk.Button(
            self.__menu,
            text="REGLES DU JEU",
            font=("Terminal", 20, "bold"),
            bg="#151C2D",
            fg="#55DDFF",
            width=15,
            height=2,
            command=self.afficher_regles
        )

        bouton_quitter = tk.Button(
            self.__menu,
            text="QUITTER",
            font=("Terminal", 20, "bold"),
            bg="#151C2D",
            fg="#FF4655",
            activebackground="#FF4655",
            activeforeground="#090B16",
            width=15,
            height=2,
            command=self.__fenetre.destroy
        )

        bouton_jouer.pack(pady=10)
        bouton_options.pack(pady=10)
        bouton_regles.pack(pady=10)
        bouton_quitter.pack(pady=10)

    def afficher_jeu(self):
        self.__menu.pack_forget()

        self.__ecran_jeu = tk.Frame(
            self.__fenetre,
            bg="#090B16"
        )

        self.__ecran_jeu.pack(fill="both", expand=True)

        titre = tk.Label(
            self.__ecran_jeu,
            text="ATAXX",
            font=("Terminal", 40, "bold"),
            fg="#55DDFF",
            bg="#090B16"
        )

        titre.pack(pady=20)

        configurations = self.__algo.get_configurations()

        scores = tk.Frame(
            self.__ecran_jeu,
            bg="#090B16"
        )

        scores.pack(pady=5)

        joueur1 = tk.Label(
            scores,
            text="JOUEUR 1",
            font=("Terminal", 20, "bold"),
            fg="#FF902E",
            bg="#090B16"
        )

        joueur1.grid(row=0, column=0, padx=50)

        score1 = tk.Label(
            scores,
            textvariable=self.__score_j1,
            font=("Terminal", 30, "bold"),
            fg="#FF902E",
            bg="#090B16"
        )

        score1.grid(row=1, column=0)

        joueur2 = tk.Label(
            scores,
            text="JOUEUR 2",
            font=("Terminal", 20, "bold"),
            fg="#55DDFF",
            bg="#090B16"
        )

        joueur2.grid(row=0, column=1, padx=50)

        score2 = tk.Label(
            scores,
            textvariable=self.__score_j2,
            font=("Terminal", 30, "bold"),
            fg="#55DDFF",
            bg="#090B16"
        )

        score2.grid(row=1, column=1)

        choix = ttk.Combobox(
            self.__ecran_jeu,
            values=configurations,
            textvariable=self.__configuration,
            state="readonly",
            font=("Terminal", 15),
            width=20
        )

        choix.pack(pady=15)

        choix.bind(
            "<<ComboboxSelected>>",
            self.choisir_configuration
        )

        self.__indicateur = tk.Label(
            self.__ecran_jeu,
            text="AU TOUR DU JOUEUR 1",
            font=("Terminal", 15, "bold"),
            fg="#FF902E",
            bg="#090B16"
        )

        self.__indicateur.pack(pady=5)

        bouton_retour = tk.Button(
            self.__ecran_jeu,
            text="RETOUR",
            font=("Terminal", 15, "bold"),
            bg="#151C2D",
            fg="#FF902E",
            command=lambda: self.retour_menu(self.__ecran_jeu)
        )

        bouton_retour.pack(side="bottom", pady=20)

        zone_plateau = tk.Frame(
            self.__ecran_jeu,
            bg="#090B16"
        )

        zone_plateau.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=10
        )

        self.__canvas = tk.Canvas(
            zone_plateau,
            bg="#151C2D",
            highlightthickness=0
        )

        # Scrollbar
        scrollbar_y = tk.Scrollbar(
            zone_plateau,
            orient="vertical",
            command=self.__canvas.yview
        )

        scrollbar_x = tk.Scrollbar(
            zone_plateau,
            orient="horizontal",
            command=self.__canvas.xview
        )

        self.__canvas.configure(
            yscrollcommand=scrollbar_y.set,
            xscrollcommand=scrollbar_x.set
        )

        self.__canvas.grid(row=0, column=0, sticky="nsew")

        scrollbar_y.grid(row=0, column=1, sticky="ns")
        scrollbar_x.grid(row=1, column=0, sticky="ew")

        zone_plateau.grid_rowconfigure(0, weight=1)
        zone_plateau.grid_columnconfigure(0, weight=1)

        self.__canvas.bind("<Button-1>", self.clic_plateau)

        self.choisir_configuration()

    def afficher_parametres(self):
        self.__menu.pack_forget()

        self.__ecran_parametres = tk.Frame(
            self.__fenetre,
            bg="#090B16"
        )

        self.__ecran_parametres.pack(fill="both", expand=True)

        titre = tk.Label(
            self.__ecran_parametres,
            text="PARAMÈTRES",
            font=("Terminal", 40, "bold"),
            fg="#55DDFF",
            bg="#090B16"
        )

        titre.pack(pady=30)

        taille = tk.Scale(
            self.__ecran_parametres,
            from_=30,
            to=80,
            orient="horizontal",
            variable=self.__taille_case,
            label="TAILLE DES CASES",
            font=("Terminal", 15),
            length=400,
            bg="#090B16",
            fg="#55DDFF"
        )

        taille.pack(pady=30)

        bouton_retour = tk.Button(
            self.__ecran_parametres,
            text="RETOUR",
            font=("Terminal", 15, "bold"),
            bg="#151C2D",
            fg="#FF902E",
            command=lambda: self.retour_menu(self.__ecran_parametres)
        )

        bouton_retour.pack(side="bottom", pady=20)

    def afficher_regles(self):
            self.__menu.pack_forget()

            self.__ecran_regles = tk.Frame(
                self.__fenetre,
                bg="#090B16"
            )

            self.__ecran_regles.pack(fill="both", expand=True)

            titre = tk.Label(
                self.__ecran_regles,
                text="RÈGLES DU JEU",
                font=("Terminal", 40, "bold"),
                fg="#55DDFF",
                bg="#090B16"
            )

            titre.pack(pady=30)

            texte = """OBJECTIF
    Posséder le plus de pions en fin de partie.
    Chaque joueur commence avec deux pions dans les coins opposés.

    DUPLICATION
    Un déplacement d'une case vers une case vide
    permet de dupliquer son pion.

    DÉPLACEMENT
    Un déplacement de deux cases libère la case de départ.
    Il est possible de sauter par-dessus un pion ou un obstacle.

    CAPTURE
    Tous les pions adverses adjacents à la case d'arrivée
    sont convertis, y compris en diagonale.

    TOURS DE JEU
    Les joueurs jouent chacun leur tour.
    Un joueur possédant encore des pions passe son tour
    uniquement si aucun déplacement n'est possible.

    FIN DE PARTIE
    La partie se termine si les deux joueurs sont bloqués
    ou si un joueur ne possède plus de pions.
    Le joueur ayant le plus de pions remporte la partie.
    En cas d'égalité, il y a match nul ."""

            regles = tk.Label(
                self.__ecran_regles,
                text=texte,
                font=("Courier New", 12),
                fg="white",
                bg="#090B16",
                justify="left",
                wraplength=850
            )

            regles.pack(pady=10)

            bouton_retour = tk.Button(
                self.__ecran_regles,
                text="RETOUR",
                font=("Courier New", 15, "bold"),
                bg="#151C2D",
                fg="#FF902E",
                command=lambda: self.retour_menu(self.__ecran_regles)
            )

            bouton_retour.pack(side="bottom", pady=20)

    def choisir_configuration(self, event=None):
        configuration = self.__configuration.get()

        if configuration == "Classique":
            configuration = "classique.txt"

        self.__algo.select_config(configuration)

        self.__joueur = 1

        plateau = self.__algo.get_board()

        self.dessiner_plateau(plateau)
        self.actualiser_scores()
        self.__selection = None
        self.__deplacements = []

    def actualiser_scores(self):
        score_j1, score_j2 = self.__algo.get_scores()

        self.__score_j1.set(str(score_j1))
        self.__score_j2.set(str(score_j2))

        if self.__joueur == 1:
            self.__indicateur.configure(
                text="AU TOUR DU JOUEUR 1",
                fg="#FF902E"
            )
        else:
            self.__indicateur.configure(
                text="AU TOUR DU JOUEUR 2",
                fg="#55DDFF"
            )

    def changer_joueur(self):
        if self.__joueur == 1:
            self.__joueur = 2
        else:
            self.__joueur = 1

        if not self.__algo.peut_jouer(self.__joueur):
            messagebox.showinfo(
                "TOUR BLOQUÉ",
                "Le joueur " + str(self.__joueur) +
                " ne peut pas jouer. Il passe son tour."
            )

            if self.__joueur == 1:
                self.__joueur = 2
            else:
                self.__joueur = 1

        self.actualiser_scores()

    def dessiner_plateau(self, plateau):
        taille = self.__taille_case.get()
        dimension = len(plateau)

        self.__canvas.delete("all")

        self.__canvas.configure(
            scrollregion=(
                0,
                0,
                dimension * taille,
                dimension * taille
            )
        )

        for ligne in range(dimension):
            for colonne in range(dimension):
                x = colonne * taille
                y = ligne * taille

                self.__canvas.create_rectangle(
                    x,
                    y,
                    x + taille,
                    y + taille,
                    fill="#151C2D",
                    outline="#34405C"
                )

                case = plateau[ligne][colonne]
                marge = taille * 0.15

                if case == 1:
                    self.__canvas.create_oval(
                        x + marge,
                        y + marge,
                        x + taille - marge,
                        y + taille - marge,
                        fill="#FF902E",
                        outline=""
                    )

                elif case == 2:
                    self.__canvas.create_oval(
                        x + marge,
                        y + marge,
                        x + taille - marge,
                        y + taille - marge,
                        fill="#55DDFF",
                        outline=""
                    )

                elif case == 3:
                    self.__canvas.create_rectangle(
                        x + marge,
                        y + marge,
                        x + taille - marge,
                        y + taille - marge,
                        fill="#596176",
                        outline=""
                    )

        if self.__selection is not None:
            ligne = self.__selection[0]
            colonne = self.__selection[1]

            x = colonne * taille
            y = ligne * taille

            self.__canvas.create_oval(
                x + 3,
                y + 3,
                x + taille - 3,
                y + taille - 3,
                outline="white",
                width=3
            )

        for case in self.__deplacements:
            ligne = case[0]
            colonne = case[1]

            x = colonne * taille + taille / 2
            y = ligne * taille + taille / 2

            rayon = taille * 0.12

            distance = max(
                abs(case[0] - self.__selection[0]),
                abs(case[1] - self.__selection[1])
            )

            if distance == 1:
                couleur = "#68E89B"
            else:
                couleur = "#F9D65C"

            self.__canvas.create_oval(
                x - rayon,
                y - rayon,
                x + rayon,
                y + rayon,
                fill=couleur,
                outline=""
            )

    def clic_plateau(self, event):
        taille = self.__taille_case.get()

        colonne = int(self.__canvas.canvasx(event.x) // taille)
        ligne = int(self.__canvas.canvasy(event.y) // taille)

        case = [ligne, colonne]

        if self.__selection is not None and case in self.__deplacements:

            if self.__algo.jouer_coup(
                    self.__selection,
                    case,
                    self.__joueur
            ):
                self.__selection = None
                self.__deplacements = []

                self.dessiner_plateau(self.__algo.get_board())
                self.actualiser_scores()

                if self.__algo.end_game():
                    self.fin_partie()
                else:
                    self.changer_joueur()

                return

        if self.__algo.selection_possible(case, self.__joueur):
            self.__selection = case
            self.__deplacements = self.__algo.possible(case)

        else:
            self.__selection = None
            self.__deplacements = []

        self.dessiner_plateau(self.__algo.get_board())


    def actualiser_scores(self):
        score_j1, score_j2 = self.__algo.get_scores()

        self.__score_j1.set(str(score_j1))
        self.__score_j2.set(str(score_j2))

    def fin_partie(self):
        gagnant = self.__algo.get_gagnant()
        score_j1, score_j2 = self.__algo.get_scores()

        if gagnant == 0:
            texte = "MATCH NUL !"
        else:
            texte = "Le joueur " + str(gagnant) + " a gagné !"

        texte += "\n\nJoueur 1 : " + str(score_j1)
        texte += "\nJoueur 2 : " + str(score_j2)
        texte += "\n\nVoulez-vous rejouer ?"

        rejouer = messagebox.askyesno(
            "FIN DE PARTIE",
            texte
        )

        if rejouer:
            self.choisir_configuration()
        else:
            self.retour_menu(self.__ecran_jeu)

    def retour_menu(self, ecran):
        ecran.destroy()
        self.__menu.pack(fill="both", expand=True)


    def lancer(self):
        self.__fenetre.mainloop()
