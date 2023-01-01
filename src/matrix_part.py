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
    
    def fill_diagonal(self, start, end):
        count = start
        while count != end:
            self.mtx[count][count] = 1
            count += 1

    def create_matrix(self):
        line = []
        count = 0
        for i in range (self.room_size * self.room_size):
            for j in range (self.room_size * self.room_size):
                line.append(0)
            self.mtx.append(line)
            line = []

    def append_in_list(*args):
        lst = []
        for i in range (1, len(args)):
            lst.append(int(args[i]))
        return lst
            
    def fill_matrix(self):
        curr_pos = 0
        test = self.append_in_list(self.room_size - self.room_size + 1, self.room_size - self.room_size + 1, -4, self.room_size - self.room_size + 1, self.room_size - self.room_size + 1)
        limit = self.room_size * self.room_size - 1 - self.room_size
                
        while curr_pos + self.room_size < limit:
            pos_start = curr_pos + self.room_size + 1
            pos_end = self.room_size * 2 - 1 + curr_pos
            count = 0
            for i in range (pos_start, pos_end):
                pos_in_list = 0
                target_pos = self.append_in_list(count + curr_pos + 1, 
                            self.room_size + count + curr_pos,
                            self.room_size + 1 + count + curr_pos,
                            self.room_size + 2 + count + curr_pos,
                            self.room_size * 2 + count + 1 + curr_pos)
                for j in range (len(self.mtx[i])):
                    if j in target_pos:
                        self.mtx[i][j] = test[pos_in_list] * 4
                        pos_in_list+=1
                count += 1
            self.fill_diagonal(2*self.room_size + curr_pos - 1, 2*self.room_size + curr_pos + 1)
            curr_pos += count + 2

    def print_matrix(self):
        for i in range (len(self.mtx)):
            for j in range (len(self.mtx[i])):
                if j + 1 == len(self.mtx[i]):
                    print(self.mtx[i][j])
                else:
                    print(self.mtx[i][j], end="\t")

    def pivot(self, start_point):
        count = start_point
        pos = start_point
        while pos < len(self.mtx):
            if abs(self.mtx[pos][start_point]) > abs(self.mtx[count][start_point]):
                count = pos
            pos += 1
        return count

    def trvec(self, mtx_1, k, i):
        lst = []
        tmp = []
        tmp_test = float(self.mtx[k][i] * - 1.0) / float(self.mtx[i][i])
        self.mtx[k] = [a + b for a, b in zip(self.mtx[k], [x * tmp_test for x in self.mtx[i]])]
        mtx_1[k] = mtx_1[k] + tmp_test * mtx_1[i]
    
    def swap(self, a, b):
        tmp = a
        a = b
        b = tmp
        return a, b

    def test(self):  
        mtx_1 = []
        res = []
        
        for i in range (self.room_size * self.room_size):
            mtx_1.append(0.0)
            res.append(0.0)
        mtx_1[self.rad_coord_x * self.room_size + self.rad_coord_y] = -300.0

        for i in range(0, len(self.mtx) - 1):
            pivot = self.pivot(i)
            tmp = self.swap(self.mtx[i], self.mtx[pivot])
            self.mtx[i] = tmp[0]
            self.mtx[pivot] = tmp[1]
            mtx_1[i],mtx_1[pivot] = mtx_1[pivot],mtx_1[i]
            for k in range(i + 1, len(self.mtx)):
                self.trvec(mtx_1, k, i)

        for i in range(len(self.mtx) - 1, -1, -1):
            for k in range(i + 1, len(self.mtx)):
                mtx_1[i] = mtx_1[i] - float(self.mtx[i][k]) * res[k]
            res[i] = mtx_1[i] / float(self.mtx[i][i])
        return res

    def matrix_part(self):
        self.create_matrix()
        self.fill_diagonal(0, self.room_size + 1)
        self.fill_diagonal((self.room_size**2 - 1) - (self.room_size), self.room_size*self.room_size)
        self.fill_matrix()
        
        self.print_matrix()
        gaussian = self.test()
        print()
        for i in  range (len(gaussian)):
            print(round(gaussian[i] + 0.001, 1))
