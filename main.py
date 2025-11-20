import json
import sys
import os
import datetime


filename = "todo_list"

def create_id(data):
    current_ids = []
    id = 1
    for value in data.values():
        if isinstance(value, dict):
            current_ids.append(int(value.get("id")))

    for ids in current_ids:
        while ids == id:
            id += 1
            print(f"creating id: {id}")
    return id

        


def add_task(filename, data: dict, task: str):
    new_id = create_id(data)
    now = datetime.datetime.now()
    default = {
            "id": str(new_id),
            "status": "unfinished", 
            "date added": f"{now:%d-%m-%Y %H:%M}"     
            }
    
    print(f"adding task...")
    temp = {task: default}
    data.update(temp)
    with open(filename, "w") as file:
        json.dump(data, file, indent=4)


def clear_task(filename, data: dict, task: str): 
    try:
        del data[task]
        print(f"deleted task: {task}")
    except KeyError:
        print("Error: No such task")
        return

    with open(filename, "w") as file:
        json.dump(data, file, indent=4)

def load_file(filename):
    if not os.path.exists(filename):
        data = {}
    else:
        with open(filename, "r") as file:
            try:
                data = json.load(file)
            except json.JSONDecodeError:
                data = {}
    return data

def list_tasks(data):
    for key, value in data.items():
        if isinstance(value, dict):
            print(key)
            for k, v in value.items():
                print("-" * 1 + f"{k}: {v}")
        else:
            print(f"{key}: {value}")
    

def main():
    try:
        cmd = sys.argv[1]
    except IndexError:
        print("ERROR: no command given")
        return

    try: 
        task = sys.argv[2]
    except IndexError:
        task = ""
 

    data = load_file(filename)
    

    if cmd == "add":
        add_task(filename, data, task)
    if cmd == "clear":
        clear_task(filename, data, task)
    if cmd == "list":
        list_tasks(data)

    return

if __name__ == "__main__":
    main()
