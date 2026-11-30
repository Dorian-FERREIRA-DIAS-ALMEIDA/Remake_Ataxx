class algorithmes:
    def __init__(self,length):
        self.__length = length
        self.__board = []
        self.__empty_square = 0
        self.__pion_j1 = 1
        self.__pion_j2 = 2
        self.__filled_square = 3

    def create_board(self):
        self.__board = [[self.__empty_square for i in range(self.__length)] for j in range(self.__length)]
        return self.__board

    def init_game(self):
        self.__board[0][0] = self.__pion_j1
        self.__board[0][-1] = self.__pion_j2
        self.__board[-1][0] = self.__pion_j2
        self.__board[-1][-1] = self.__pion_j1

    def layer1(self):
        for i in range(1, self.__length - 1):
            self.__board[i][i] = self.__filled_square
            self.__board[i][-i - 1] = self.__filled_square
        if self.__length % 2 == 1:
            self.__board[self.__length // 2][self.__length // 2] = self.__empty_square

    def possible(self, selected_square):
        pass


a = algorithmes(7)
algorithmes.create_board(a)
algorithmes.init_game(a)
algorithmes.layer1(a)

