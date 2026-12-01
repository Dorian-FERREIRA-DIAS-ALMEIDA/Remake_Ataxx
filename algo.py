import os

class algorithmes:
    def __init__(self):
        self.__length = 0
        self.__board = []
        self.__folder_config= "C:/Users/doria/PycharmProjects/Remake_Ataxx/config"
        self.__list_config = [f for f in os.listdir(self.__folder_config)]
        self.__empty_square = 0
        self.__pion_j1 = 1
        self.__pion_j2 = 2
        self.__filled_square = 3
        print(self.__list_config)

    def select_config(self,name_config):
        for name in self.__list_config:
            if name == name_config:
                for line in :
                    for i in line:
                        self.__length = len(line)
                        if i==3:
                            self.__board[line][i] = self.__filled_square
                        elif i==1:
                            self.__board[line][i] = self.__pion_j1
                        elif i==2:
                            self.__board[line][i] = self.__pion_j2
                        else:
                            self.__board[line][i] = self.__empty_square

    def init_game(self):
        self.__board[0][0] = self.__pion_j1
        self.__board[0][-1] = self.__pion_j2
        self.__board[-1][0] = self.__pion_j2
        self.__board[-1][-1] = self.__pion_j1

    def possible(self, selected_square):
        list_possible = []
        for i in [[selected_square[0]-1,selected_square[1]-1],[selected_square[0]-1,selected_square[1]],[selected_square[0]-1,selected_square[1]+1],[selected_square[0],selected_square[1]-1],[selected_square[0],selected_square[1]+1],[selected_square[0]+1,selected_square[1]-1],[selected_square[0]+1,selected_square[1]],[selected_square[0]+1,selected_square[1]+1]]:
            if 0<=i[0]<=self.__length-1 and 0<=i[1]<=self.__length-1 and self.__board[i[0]][i[1]] == self.__empty_square:
                list_possible.append(i)
        return list_possible

    def next2eachother(self, selected_square):
        for i in [[selected_square[0]-1,selected_square[1]-1],[selected_square[0]-1,selected_square[1]],[selected_square[0]-1,selected_square[1]+1],[selected_square[0],selected_square[1]-1],[selected_square[0],selected_square[1]+1],[selected_square[0]+1,selected_square[1]-1],[selected_square[0]+1,selected_square[1]],[selected_square[0]+1,selected_square[1]+1]]:
            if 0<=i[0]<=self.__length-1 and 0<=i[1]<=self.__length-1:
                if self.__board[i[0]][i[1]] == self.__pion_j1 and selected_square==self.__pion_j2:
                    self.__board[i[0]][i[1]] = self.__pion_j2
                    return self.next2eachother([i[0],i[1]])
                elif self.__board[i[0]][i[1]] == self.__pion_j2 and selected_square==self.__pion_j1:
                    self.__board[i[0]][i[1]] = self.__pion_j1
                    return self.next2eachother([i[0],i[1]])

    def move_close(self,next_square,j):
        if j==1:
            self.__board[next_square[0]][next_square[1]] = self.__pion_j1
        else:
            self.__board[next_square[0]][next_square[1]] = self.__pion_j2
        self.next2eachother(next_square)

    def move_far(self,previous_square,next_square,j):
        self.__board[next_square[0]][next_square[1]],self.__board[previous_square[0]][previous_square[1]] = self.__board[previous_square[0]][previous_square[1]],self.__board[next_square[0]][next_square[1]]
        self.next2eachother(next_square)

a=algorithmes()
a.select_config("config1.txt")

