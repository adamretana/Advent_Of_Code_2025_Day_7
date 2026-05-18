class Tachyon:
    def __init__(self, pos_x, pos_y, number_tachyons=1):
        self.x = pos_x
        self.y = pos_y
        self.number_of_tachyons = number_tachyons

if __name__ == "__main__": 
    Active_Tachyons = []

    Active_Tachyons.append(Tachyon(0,0))

    for tachyon in Active_Tachyons:
        print("x: {}, y:{}".format(tachyon.x, tachyon.y))