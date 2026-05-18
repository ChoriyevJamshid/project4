import db
from service import Parser

categories = ["business"]

if __name__ == "__main__":
    category_parser = Parser(category=categories[0])
    data = category_parser.parse()

    db.create_database()
    db.write_to_database(data)
