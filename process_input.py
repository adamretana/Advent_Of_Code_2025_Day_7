def process_input(filename):
    f = open(filename, mode='r', newline='\n')

    text = f.readlines()
    start_position = text[0].index("S")
    #start_position = int
    splitter_positions = []
    init_board_list = []
    for row, row_index in zip(text,range(len(text))):
        row_list = []
        for col, col_index in zip(row, range(len(row))):
            if col == "\n": break
            if col == "^":
                splitter_positions.append([col_index, row_index])
            row_list.append(col)
        init_board_list.append(row_list)
    return start_position, splitter_positions, init_board_list

if __name__ == "__main__": 
    start, splitters, board = process_input('test_input.txt')

    for row in board:
        line_output = ''
        for col in row:
            line_output += col
        print(line_output)
    print(start)
    print(splitters)
    