import json
import sys




def read_json(path: str) -> dict:
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    return data


def write_json(path: str, data: dict):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)


def change_value(data: dict, id_test: int, value_test: str):


    if isinstance(data, dict):
        stack = [data]

        while stack:
            current = stack.pop()
            if isinstance(current, dict):
                
                for key, value in current.items():
                    if key == "id":
                        if current['id'] == id_test:
                            current["value"] = value_test
                            return True
                        
                    if isinstance(value, (list, dict)):             
                        stack.append(value)
                        continue

            if isinstance(current, list):
                for element in current:
                    if isinstance(element, (dict, list)):
                        stack.append(element)




if __name__ == "__main__":




    try:
        tests = sys.argv[1]  # Путь к файлу с тестами
        values = sys.argv[2]  # Путь к файлу с данными по значениям
        report = sys.argv[3]  # путь к заполненому файлу

    

        data = read_json(tests)
        values = read_json(values)

        for item in values["values"]:
            change_value(data, item["id"], item["value"])

        write_json(report, data)
    except:
        pass