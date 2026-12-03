import random,math
class SudokuGenerator:
    def __init__(self, row_length, removed_cells):
        self.row_length=row_length
        self.removed_cells=removed_cells
        self.board = []
        for row in range(self.row_length):
            row=[]
            for col in range(self.row_length):
                row.append(0)
            self.board.append(row)
        self.box_length = int(math.sqrt(self.row_length))
    def get_board(self):
        return self.board
    def print_board(self):
        for row in self.board:
            print(row)
    def valid_in_row(self, row, num):
        if num in self.board[row]:
            return False
        else:
            return True
    def valid_in_col(self, col, num):
        for row in self.board:
            if num == row[col]:
                return False
        return True
    def valid_in_box(self, row_start, col_start, num):
        for row in self.board[row_start:row_start+3]:
            for col in row[col_start:col_start+3]:
                if num == col:
                    return False
        return True
    def is_valid(self, row, col, num):
        if self.valid_in_row(row, num)==False:
            return False
        if self.valid_in_col(col, num)==False:
            return False
        row_start=(row//3)*3
        col_start=(col//3)*3
        if self.valid_in_box(row_start, col_start, num)==False:
            return False
        return True
    def fill_box(self, row_start, col_start):
        list=[]
        for row in range(row_start, row_start+3):
            for col in range(col_start, col_start+3):
                num=random.randint(1,9)
                while num in list:
                    num=random.randint(1,9)
                list.append(num)
                self.board[row][col]=num
    def fill_diagonal(self):
        for row in range(0,7,3):
            self.fill_box(row,row)
    def fill_remaining(self, row, col):
        if col >= self.row_length and row < self.row_length - 1:
            row += 1
            col = 0
        if row >= self.row_length and col >= self.row_length:
            return True
        if row < self.box_length:
            if col < self.box_length:
                col = self.box_length
        elif row < self.row_length - self.box_length:
            if col == int(row // self.box_length * self.box_length):
                col += self.box_length
        else:
            if col == self.row_length - self.box_length:
                row += 1
                col = 0
                if row >= self.row_length:
                    return True

        for num in range(1, self.row_length + 1):
            if self.is_valid(row, col, num):
                self.board[row][col] = num
                if self.fill_remaining(row, col + 1):
                    return True
                self.board[row][col] = 0
        return False
    def fill_values(self):
        self.fill_diagonal()
        self.fill_remaining(0, self.box_length)
    def remove_cell(self):
        count=0
        row=random.randint(0,8)
        col=random.randint(0,8)
        while count<self.removed_cells:
            while self.board[row][col]==0:
                row = random.randint(0, 8)
                col = random.randint(0, 8)
            self.board[row][col]=0
            count+=1
def generate_sudoku(size, removed):
    sudoku = SudokuGenerator(size, removed)
    sudoku.fill_values()
    board = sudoku.get_board()
    sudoku.remove_cell()
    board = sudoku.get_board()
    return board
