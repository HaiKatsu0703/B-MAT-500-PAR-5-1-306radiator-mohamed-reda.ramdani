import sys

class Matrix:
    def __init__(self):
        self.list_args = []
        self.room_size = int(sys.argv[1])
        self.rad_coord_x = int(sys.argv[2])
        self.rad_coord_y = int(sys.argv[3])
        self.mtx = []


    def put_args_in_list(self):
        for i in range(1, len(sys.argv)):
            self.list_args.append(sys.argv[i])
    
    def fill_diagonal(self, pos):
        for i in range (self.room_size+1):
            self.mtx[pos][pos] = 1
            pos+=1

    def create_matrix(self):
        line = []
        count = 0
        for i in range (self.room_size * self.room_size):
            for j in range (self.room_size * self.room_size):
                line.append(0)
            self.mtx.append(line)
            line = []
    
    def print_matrix(self):
        for i in range (len(self.mtx)):
            print(self.mtx[i])

    def matrix_part(self):
        self.create_matrix()
        self.fill_diagonal(0)
        self.fill_diagonal((self.room_size**2 - 1) - (self.room_size))
        #self.print_matrix()
        

        #self.put_args_in_list()
        #print("self.room_size =", self.room_size, "\tself.rad_coord_x =", self.rad_coord_x, "\tself.rad_coord_y =", self.rad_coord_y)
        #print("self.list_args =", self.list_args)
