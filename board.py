import Tachyon

class Board:
    def __init__(self, start=int, splitters=list[int], board=list[list[str]], board_dims=None):
        self.start = start
        self.splitters = splitters
        self.tachyons = [Tachyon.Tachyon(self.start,1)]
        self.board = board
        #self.board = [['.' for col in range(board_dims[0])] for row in range(board_dims[1])]
        #self.board[self.start[1]][self.start[0]] = 'S'
        #for splitter in self.splitters:
        #       self.board[splitter[1]][splitter[0]] = '^'

    def propogate_classical_tachyons(self):
        new_tachyons = []
        to_delete_tachyons = []
        curr_tachyon_positions = []
        splittings = 0
        #print("total Tachyons " + str(len(self.tachyons)))
        for tachyon, tachyon_index in zip(self.tachyons, range(len(self.tachyons))):
            #print("x: {}, y: {}".format(tachyon.x,tachyon.y))
            if self.board[tachyon.y+1][tachyon.x] == '^':
                left_split = [tachyon.x-1, tachyon.y+1]
                right_split = [tachyon.x+1, tachyon.y+1]
                if right_split not in curr_tachyon_positions:
                    new_tachyons.append(Tachyon.Tachyon(tachyon.x+1, tachyon.y+1))
                    curr_tachyon_positions.append(right_split)
                if left_split not in curr_tachyon_positions:
                    tachyon.x, tachyon.y = tachyon.x-1, tachyon.y+1
                    curr_tachyon_positions.append(left_split)
                else: 
                    to_delete_tachyons.append(tachyon_index)
                splittings += 1
                #print(splittings)
            else:
                down_motion = [tachyon.x, tachyon.y+1]
                if down_motion not in curr_tachyon_positions:
                    tachyon.x, tachyon.y = tachyon.x, tachyon.y+1
                    curr_tachyon_positions.append(down_motion)
                else: to_delete_tachyons.append(tachyon_index)
        if to_delete_tachyons:
            new_tachyon_list = []
            for tachyon_index in range(len(self.tachyons)):
                if tachyon_index not in to_delete_tachyons:
                    new_tachyon_list.append(self.tachyons[tachyon_index])
                #else:
                #    check = self.tachyons[tachyon_index]
                #    print("left split checker: x: {}, y: {}".format(check.x,check.y))
            self.tachyons = new_tachyon_list
        if new_tachyons: 
            for new_tachyon in new_tachyons:
                self.tachyons.append(new_tachyon)

        return splittings
    
    def bundle_tachyons(self):
        bundled_tachyons_list = []
        current_row = self.tachyons[0].y
        overlapping_tachyon_values = [0 for i in range(len(self.board[0]))]
        for tachyon, tachyon_index in zip(self.tachyons, range(len(self.tachyons))):
            overlapping_tachyon_values[tachyon.x] += tachyon.number_of_tachyons
        for col, number_of_tachyons in zip(range(len(overlapping_tachyon_values)), overlapping_tachyon_values):
            if number_of_tachyons > 0:
                bundled_tachyons_list.append(Tachyon.Tachyon(col, current_row, number_of_tachyons))
        self.tachyons = bundled_tachyons_list

        return sum(overlapping_tachyon_values)
    
    def propogate_quantum_tachyons(self):
        new_tachyons = []
        #print("total Tachyons " + str(len(self.tachyons)))
        for tachyon, tachyon_index in zip(self.tachyons, range(len(self.tachyons))):
            #print("x: {}, y: {}".format(tachyon.x,tachyon.y))
            if self.board[tachyon.y+1][tachyon.x] == '^':
                new_tachyons.append(Tachyon.Tachyon(tachyon.x+1, tachyon.y+1, tachyon.number_of_tachyons))
                tachyon.x, tachyon.y = tachyon.x-1, tachyon.y+1
            else:
                tachyon.x, tachyon.y = tachyon.x, tachyon.y+1
        if new_tachyons: 
            for new_tachyon in new_tachyons:
                self.tachyons.append(new_tachyon)
            self.bundle_tachyons()
            
        return None
    
    def sum_tachyons(self):
        total_tachyons = 0
        for tachyon in self.tachyons:
            total_tachyons += tachyon.number_of_tachyons

        return total_tachyons

    def update_board(self):
        for tachyon in self.tachyons:
            self.board[tachyon.y][tachyon.x] = '|'

    def render_board(self):
        for row in self.board:
            line_output = ''
            for col in row:
                line_output += col
            print(line_output)

if __name__ == "__main__": 
    start = [8, 0]
    splitters = [[8, 2], [7,4], [9,4], [6,6], [8,6], [10,6], [5,8], [7,8], [11,8]]
    board_dimensions = [15,10]
    b1 = Board(start, splitters, board_dimensions)

    total_splittings = 0

    b1.render_board()
    b1.update_board()
    #b1.render_board()
    for tick in range(board_dimensions[1]-2):
        total_splittings += b1.propogate_tachyons()
        b1.update_board()
        print("total " + str(total_splittings))
        b1.render_board()