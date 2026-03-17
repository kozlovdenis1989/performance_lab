import sys


def read_file(file_path: str) -> list: 
      
    result = []

    with open(file_path, 'r', encoding='utf-8') as f:
        for line in f:
                result.append(int(line.strip()))
    return result



def check_nums(nums: list) -> bool | int:

    nums.sort()
    median_el = nums[len(nums)//2]
    count_steps = 0
    for num in nums:
        count_steps += (abs(num - median_el))
        if count_steps > 20:
             return False

    return count_steps


if __name__ == "__main__":

    try:
        path_nums = sys.argv[1]  # Путь к файлу с данными 

        nums = read_file(path_nums)
        res = check_nums(nums)

        if res == False:
            print("20 ходов недостаточно для приведения всех элементов массива к одному числу")
        else:
            print(res)
    except:
        pass
    
    