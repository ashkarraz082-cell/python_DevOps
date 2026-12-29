person_1 = {"first_name": "John",
             "last_name": "Doe",
             "age": 44, 
             "is_artist": True}
person_2= {"first_name": "leo",
             "last_name": "messi",
             "age": 37, 
             "is_artist": False}
person_1_name = person_1["first_name"]
person_1_updated = person_1.get("first_name", "jane")
