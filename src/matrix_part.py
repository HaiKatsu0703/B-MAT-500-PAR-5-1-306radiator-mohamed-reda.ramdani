import sys

class Matrix:
    def __init__(self):
        self.room_size = int(sys.argv[1])
        self.rad_coord_x = int(sys.argv[2])
        self.rad_coord_y = int(sys.argv[3])
        self.list_args = []


    def put_args_in_list(self):
        for i in range(1, len(sys.argv)):
            self.list_args.append(sys.argv[i])


    def matrix_part(self):
        self.put_args_in_list()
        print("self.room_size =", self.room_size, "\tself.rad_coord_x =", self.rad_coord_x, "\tself.rad_coord_y =", self.rad_coord_y)
        print("self.list_args =", self.list_args)
