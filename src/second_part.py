import sys
from src.matrix_part import *

class SecondPart:
    def __init__(self):
        self.mtx  = Matrix()
        self.room_size = int(sys.argv[1])
        self.rad_x = int(sys.argv[2])
        self.rad_y = int(sys.argv[3])
        self.room_point_x = int(sys.argv[4])
        self.room_point_y = int(sys.argv[5])
        self.list_args = []


    def put_args_in_list(self):
        for i in range(1, len(sys.argv)):
            self.list_args.append(sys.argv[i])


    def second_part(self):
        self.mtx.create_matrix()
        self.mtx.fill_diagonal(0, self.room_size + 1)
        self.mtx.fill_diagonal((self.room_size**2 - 1) - (self.room_size), self.room_size*self.room_size)
        self.mtx.fill_matrix()
        gaussian = self.mtx.test()
        point_room = self.room_size * self.room_point_x + self.room_point_y
        print(round(gaussian[point_room] + 0.001, 1))
