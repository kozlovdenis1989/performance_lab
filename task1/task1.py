import sys

def get_path(n, m):
    path = []
    current = 0
    my_list = list(range(1, n + 1))
    
    while True:
        path.append(str(my_list[current]))
        current = (current + m - 1) % n
        if current == 0:
            break
    return "".join(path)

if __name__ == "__main__":
    try:
        n1, m1 = int(sys.argv[1]), int(sys.argv[2])
        n2, m2 = int(sys.argv[3]), int(sys.argv[4])
        
        result1 = get_path(n1, m1)
        result2 = get_path(n2, m2)
        
        print(result1 + result2)
    except:
        pass
