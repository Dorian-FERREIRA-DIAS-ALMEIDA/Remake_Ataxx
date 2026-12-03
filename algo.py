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

    def select_config(self, name_config):
        for i, name in enumerate(self.__list_config):
            if name == name_config:
                with open("config/"+name,"r") as f:
                    self.__length = len(f.readline())-1
                    content= f.read().replace("\n", "")
                    for j in range(-1,self.__length-1):
                        temp_list = []
                        for character in range(j*self.__length,(j+1)*self.__length):
                            temp_list.append(int(content[character]))
                        self.__board.append(temp_list)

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

    def end_game(self):
        for i in self.__board:
            if self.__board[i] == self.__pion_j1 or self.__board[i] == self.__pion_j2:
                if not self.possible(self.__board[i])==[]:
                    return True
        return False


a=algorithmes()

