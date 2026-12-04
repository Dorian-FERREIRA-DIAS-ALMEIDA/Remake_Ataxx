import os
class algorithmes:
    def __init__(self):
        self.__length = 0
        self.__board = []
        self.__folder_config= "config"
        self.__list_config = [f for f in os.listdir(self.__folder_config)]
        self.__empty_square = 0
        self.__pion_j1 = 1
        self.__pion_j2 = 2
        self.__filled_square = 3

    def get_board(self):
        return [ligne.copy() for ligne in self.__board]

    def get_configurations(self):
        configurations = ["Classique"]

        for fichier in sorted(os.listdir(self.__folder_config)):
            if fichier.endswith(".txt") and fichier != "classique.txt":
                configurations.append(fichier)

        return configurations

    def select_config(self, name_config):
        self.__board = []

        with open("config/" + name_config, "r") as f:
            for ligne in f:
                temp_list = []

                for caractere in ligne.strip():
                    temp_list.append(int(caractere))

                self.__board.append(temp_list)

        self.__length = len(self.__board)

    def peut_jouer(self, joueur):
        for ligne in range(self.__length):
            for colonne in range(self.__length):
                if self.__board[ligne][colonne] == joueur:
                    if self.possible([ligne, colonne]) != []:
                        return True

        return False

    def possible(self, selected_square):
        list_possible = []

        for i in range(-2, 3):
            for j in range(-2, 3):
                ligne = selected_square[0] + i
                colonne = selected_square[1] + j

                if 0 <= ligne < self.__length and 0 <= colonne < self.__length:
                    if self.__board[ligne][colonne] == self.__empty_square:
                        list_possible.append([ligne, colonne])

        return list_possible

    def next2eachother(self, selected_square):
        for i in [[selected_square[0]-1,selected_square[1]-1],[selected_square[0]-1,selected_square[1]],[selected_square[0]-1,selected_square[1]+1],[selected_square[0],selected_square[1]-1],[selected_square[0],selected_square[1]+1],[selected_square[0]+1,selected_square[1]-1],[selected_square[0]+1,selected_square[1]],[selected_square[0]+1,selected_square[1]+1]]:
            if 0<=i[0]<=self.__length-1 and 0<=i[1]<=self.__length-1:
                if self.__board[i[0]][i[1]] == self.__pion_j1 and self.__board[selected_square[0]][selected_square[1]] == self.__pion_j2:
                    self.__board[i[0]][i[1]] = self.__pion_j2
                    return self.next2eachother([i[0],i[1]])
                elif self.__board[i[0]][i[1]] == self.__pion_j2 and self.__board[selected_square[0]][selected_square[1]] == self.__pion_j1:
                    self.__board[i[0]][i[1]] = self.__pion_j1
                    return self.next2eachother([i[0],i[1]])



    def selection_possible(self, case, joueur):
        ligne = case[0]
        colonne = case[1]

        if not (0 <= ligne < self.__length
                and 0 <= colonne < self.__length):
            return False

        if self.__board[ligne][colonne] != joueur:
            return False

        return self.possible(case) != []





    def move_close(self,next_square,j):
        if j==1:
            self.__board[next_square[0]][next_square[1]] = self.__pion_j1
        else:
            self.__board[next_square[0]][next_square[1]] = self.__pion_j2
        self.next2eachother(next_square)

    def move_far(self,previous_square,next_square,j):
        self.__board[next_square[0]][next_square[1]],self.__board[previous_square[0]][previous_square[1]] = self.__board[previous_square[0]][previous_square[1]],self.__board[next_square[0]][next_square[1]]
        self.next2eachother(next_square)

    def jouer_coup(self, depart, arrivee, joueur):
        if not self.selection_possible(depart, joueur):
            return False

        if arrivee not in self.possible(depart):
            return False

        distance = max(
            abs(arrivee[0] - depart[0]),
            abs(arrivee[1] - depart[1])
        )

        if distance == 1:
            self.move_close(arrivee, joueur)

        elif distance == 2:
            self.move_far(depart, arrivee, joueur)

        else:
            return False

        return True

    def end_game(self):
        score_j1, score_j2 = self.get_scores()

        if score_j1 == 0 or score_j2 == 0:
            return True

        if not self.peut_jouer(1) and not self.peut_jouer(2):
            return True

        return False

    def get_gagnant(self):
        score_j1, score_j2 = self.get_scores()

        if score_j1 > score_j2:
            return 1
        elif score_j2 > score_j1:
            return 2
        else:
            return 0

    def print_board(self):
        print(self.__board)

    def get_scores(self):
        score_j1 = 0
        score_j2 = 0

        for ligne in self.__board:
            for case in ligne:
                if case == 1:
                    score_j1 += 1
                elif case == 2:
                    score_j2 += 1

        return score_j1, score_j2
if __name__ == "__main__":
    a = algorithmes()
    a.select_config("config9.txt")
    a.print_board()
    a.next2eachother([6, 0])
    a.print_board()
    a.end_game()
