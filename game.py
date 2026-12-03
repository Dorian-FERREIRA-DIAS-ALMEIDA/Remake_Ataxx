#Fenetre

import tkinter as tk
from tkinter import ttk
from algo import algorithmes

class Jeu:
    def __init__(self):
        self.__fenetre = tk.Tk()

        self.__fenetre.title("Ataxx - Arcade Edition")
        self.__fenetre.geometry("1000x750")
        self.__fenetre.configure(bg="#090B16")
        self.__fenetre.resizable(False, False)
        self.__configuration = tk.StringVar(value="Classique")
        self.__taille_case = tk.IntVar(value=60)
        self.__algo = algorithmes()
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

        configurations = [
            "Classique",
            "config1.txt",
            "config2.txt",
            "config3.txt",
            "config4.txt",
            "config5.txt",
            "config6.txt",
            "config7.txt",
            "config8.txt"
        ]

        choix = ttk.Combobox(
            self.__ecran_jeu,
            values=configurations,
            textvariable=self.__configuration,
            state="readonly",
            font=("Courier New", 15),
            width=20
        )

        choix.pack(pady=15)

        choix.bind("<<ComboboxSelected>>", self.choisir_configuration)

        self.__canvas = tk.Canvas(
            self.__ecran_jeu,
            width=7 * self.__taille_case.get(),
            height=7 * self.__taille_case.get(),
            bg="#151C2D",
            highlightthickness=0
        )

        self.__canvas.pack(pady=20)
        plateau = [
            [2, 0, 0, 0, 0, 0, 1],
            [0, 0, 0, 0, 0, 0, 0],
            [0, 0, 3, 0, 3, 0, 0],
            [0, 0, 0, 0, 0, 0, 0],
            [0, 0, 3, 0, 3, 0, 0],
            [0, 0, 0, 0, 0, 0, 0],
            [1, 0, 0, 0, 0, 0, 2]
        ]

        self.dessiner_plateau(plateau)

        bouton_retour = tk.Button(
            self.__ecran_jeu,
            text="RETOUR",
            font=("Terminal", 15, "bold"),
            bg="#151C2D",
            fg="#FF902E",
            command=lambda: self.retour_menu(self.__ecran_jeu)
        )

        bouton_retour.pack(side="bottom", pady=20)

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
            font=("Courier New", 40, "bold"),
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
            font=("Courier New", 15),
            length=400,
            bg="#090B16",
            fg="#55DDFF"
        )

        taille.pack(pady=30)

        bouton_retour = tk.Button(
            self.__ecran_parametres,
            text="RETOUR",
            font=("Courier New", 15, "bold"),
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
                font=("Courier New", 40, "bold"),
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

    def choisir_configuration(self, event):
        configuration = self.__configuration.get()

        if configuration == "Classique":
            print("Plateau classique sélectionné")
        else:
            chemin = "config/" + configuration
            print(chemin)

    def dessiner_plateau(self, plateau):
        taille = self.__taille_case.get()
        dimension = len(plateau)

        self.__canvas.delete("all")

        self.__canvas.configure(
            width=dimension * taille,
            height=dimension * taille
        )

        for ligne in range(dimension):
            for colonne in range(dimension):
                x = colonne * taille
                y = ligne * taille

                self.__canvas.create_rectangle(
                    x, y,
                    x + taille, y + taille,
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

    def retour_menu(self, ecran):
        ecran.destroy()
        self.__menu.pack(fill="both", expand=True)


    def lancer(self):
        self.__fenetre.mainloop()
