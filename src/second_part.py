import sys

class SecondPart:
    def __init__(self):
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
        self.put_args_in_list()
        print("self.room_size =", self.room_size, "\tself.rad_x =", self.rad_x, "\tself.rad_y =", self.rad_y, "\tself.room_point_x =", self.room_point_x, "\tself.room_point_y =", self.room_point_y)
        print("self.list_args =", self.list_args)
