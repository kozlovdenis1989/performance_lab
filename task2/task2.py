
from decimal import Decimal, getcontext
import sys



def read_file(file_path: str) -> list:   
    result = []

    with open(file_path, 'r', encoding='utf-8') as f:
        for line in f:
                result.append(line.strip().split())
    return result


def check_circle(circle: list, points: list) -> list:

    getcontext().prec = 100
    x0, y0 = Decimal(circle[0][0]), Decimal(circle[0][1])
    a, b = Decimal(circle[1][0]), Decimal((circle[1][1]))

    for point_1, point_2 in points:
        x, y = Decimal(point_1), Decimal(point_2)
        res = ((x - x0)**2 / a**2) + ((y - y0)**2 / b**2)
        if res < 1:
            print(1)
        elif res == 1:
            print(0)
        else:
            print(2)
    
   
    
    
    
if __name__ == "__main__":

    try:
        f1 = sys.argv[1]
        f2 = sys.argv[2]
        
        circle_data = read_file(f1)
        points_data = read_file(f2)
        
        check_circle(circle_data, points_data)
    except:
        pass
        




