import random
from datetime import datetime
import json
import pyperclip
import os

run = True

def clear():
    os.system('cls')

def back():
    input("for back press enter")
    clear()

with open("blueprints.json", "r", encoding="utf-8") as file:
        blueprints = json.load(file)

def blueprint_add():
    blueprints.append(blueprint)
    save_blueprint()

def save_statistic():
    with open("statistic.json", "w", encoding="utf-8") as file:
        json.dump(statistic, file, indent=4, ensure_ascii=False)

def load_statistic():
    global statistic
    with open("statistic.json", "r", encoding="utf-8") as file:
        statistic = json.load(file)

load_statistic()

def save_blueprint():
    with open("blueprints.json", "w", encoding="utf-8") as file:
        json.dump(blueprints, file, indent=4, ensure_ascii=False)

def statistic_add(name, count=1):
    statistic[name] += count
    save_statistic()

def pclear():
    global name, string
    name = ""
    string = ""

def import_blueprint():
    global name, string, Impmode, namestring, blueprint, time, pasread, logread
    while True:
        print("Add blueprint to database")
        print("Choose paste mode 1. name, string 2. name:string (in 1 line)")
        try:
            Impmode = int(input("Enter choice: "))
            pass
        except ValueError:
            print("Enter number!")
            clear()
            continue
        if Impmode == 1:
            name = input("Enter name: ")
            string = input("Paste string: ")
            time = datetime.now().strftime("%Y-%m-%d")
            blueprint = {
                "name": name,
                "blueprint_string": string,
                "added": time
            }
            pclear()
            blueprint_add()
            back()
            break
        elif Impmode == 2:
            namestring = input("-name:str- ")
            name, string = namestring.split(":", 1)
            time = datetime.now().strftime("%Y-%m-%d")
            blueprint = {
                "name": name,
                "blueprint_string": string,
                "added": time
            }
            pclear()
            blueprint_add()
            back()
            break
        else:
            clear()
            continue

def exp_blueprint():
    print("Blueprints in database")
    global blueprints
    while True:
        try:
            with open("blueprints.json", "r", encoding="utf-8") as file:
                blueprints = json.load(file)
            print("-" * 20)
            for account in blueprints:
                print(f"Name: {account['name']}")
                print(f"Blueprint string: {account['blueprint_string']}")
                print(f"Time: {account['added']}")
                print("-" * 20)
            break
        except:
            print("Open files filed")
            back()
            break

def del_blueprint():
    print("Delete blueprint")
    while True:
        try:
            name_bl_del = input("Enter name of blueprint which you want to delete: ")
            break
        except:
            print("Unknown error")
            back
    for blueprint in blueprints:
        if blueprint["name"] == name_bl_del:
            blueprints.remove(blueprint)
            save_blueprint()
            break
        else:
            print("Blueprint not found")
            back()

def menu():
    global mode
    print("woasx`s FactorioHelper")
    print("1. Import blueprint")
    print("2. Check database")
    print("3. Delete blueprint")
    print("4. Exit")
    while True:
        try:
            mode = int(input("Enter choice: "))
            return mode
        except ValueError:
            clear()
            print("Enter number!")
            continue

while run:
    mode = menu()
    if mode == 1:
        import_blueprint()
    elif mode == 2:
        exp_blueprint()
    elif mode == 3:
        del_blueprint()
    elif mode == 4:
        break
    else:
        print("choose between 1 - 4")
        continue