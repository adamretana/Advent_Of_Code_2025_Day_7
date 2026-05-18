import Tachyon

def populate_board(board_list, start_pos, splitter_positions, tachyons):
    board_list[start_pos[1]][start_pos[0]] = 'S'
    for splitter in splitter_positions:
        board_list[splitter[1]][splitter[0]] = '^'
    for tachyon in tachyons:
        board_list[tachyon.y][tachyon.x] = '|'
    return board_list

def render_board(start, splitter_positions, tachyons):
    base_board_list = [['.' for col in range(10)] for row in range(10)]
    board_list = populate_board(base_board_list, start, splitter_positions, tachyons)

    for row in board_list:
        line_output = ''
        for col in row:
            line_output += col
        print(line_output)

def main():
    start = [5, 0]
    splitters = [[5, 2]]
    tachyons = [Tachyon.Tachyon(5,1)]

    render_board(start, splitters, tachyons)

#main()

#print(['.' for col in range(10)])
print([['.' for col in range(5)] for row in range(10)])