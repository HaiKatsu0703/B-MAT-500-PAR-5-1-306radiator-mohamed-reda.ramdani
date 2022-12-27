import sys
from src.matrix_part import *
from src.second_part import *


def display_usage():
    print("USAGE\n"
          "\t./306radiator n ir jr [i j]\n"
          "\nDESCRIPTION\n"
          "\tn\t\tsize of the room\n"
          "\t(ir, jr)\tcoordinates of the radiator\n"
          "\t(i, j)\t\tcoordinates of a point in the room\n")
    return 0


def get_nb_type(type, int):
    try:
        type(int)
        status = True
    except:
        status = False
    return status


def args_handling(argv):

    if len(argv) == 2 and (argv[1] == "-h" or argv[1] == "-help"):
        return display_usage()
    if len(argv) < 4 or len(sys.argv) > 6 or len(argv) == 5:
            print("ERROR : Invalid len of parameter", file=sys.stderr)
            return 84
    for i in range(1, len(argv)):
        if get_nb_type(int, argv[i]) == False:
            print("ERROR : Invalid type of argument", file=sys.stderr)
            return 84
    if len(sys.argv) == 4:
        mtr = Matrix()
        if mtr.room_size < 1 or mtr.room_size <= mtr.rad_coord_x or mtr.room_size <= mtr.rad_coord_y:
            print("ERROR : Invalid parameters", file=sys.stderr)
            return 84
        mtr.matrix_part()
    elif len(sys.argv) == 6:
        sp = SecondPart()
        if sp.room_size < 1 or sp.room_size <= sp.rad_x or sp.room_size <= sp.rad_y or sp.room_size <= sp.room_point_x or sp.room_size <= sp.room_point_y:
            print("ERROR : Invalid parameters", file=sys.stderr)
            return 84
        sp.second_part()
