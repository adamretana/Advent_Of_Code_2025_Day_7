import board
import process_input
import time

if __name__ == "__main__": 
    #filename = "test_input.txt"
    #filename = "input.txt"
    filename = "input2.txt"

    start, splitters, init_board = process_input.process_input(filename)
    
    b1 = board.Board(start, splitters, init_board)

    def classical_propugation():
        total_splittings = 0

        b1.render_board()
        b1.update_board()
        for tick in range(len(init_board)-2):
            total_splittings += b1.propogate_classical_tachyons()
            b1.update_board()
            #print("total splittings: " + str(total_splittings))
            #b1.render_board()
            #time.sleep(.5)
        print("total splittings: " + str(total_splittings))
        b1.render_board()

    def quantum_propugation():
        #b1.render_board()
        b1.update_board()
        for tick in range(len(init_board)-2):
            #print(len(b1.tachyons))
            print(str(b1.sum_tachyons()))
            #print(tick)
            b1.propogate_quantum_tachyons()
            b1.update_board()
            #b1.render_board()
            #time.sleep(.5)
        print("total timelines(tachyons): " + str(b1.sum_tachyons()))
        b1.render_board()

    #classical_propugation()
    quantum_propugation()
