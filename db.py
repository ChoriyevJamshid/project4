import os
import json


def create_database(filename="data.json"):

    if os.path.exists(filename):
        print("File already exists....")
        return

    with open(filename, mode="w", encoding="utf-8") as databse_json:
        json.dump([], databse_json, ensure_ascii=False, indent=4)


    print("File created....")



def write_to_database(data: list):

    if not os.path.exists("data.json"):
        print("File doesn't exists....")

    with open("data.json", mode="w", encoding="utf-8") as databse_json:
        json.dump(data, databse_json, ensure_ascii=False, indent=4)

    print("Data wrote into database...")




