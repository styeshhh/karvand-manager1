import json  # noqa: F401
import os  # noqa: F401
msg = '''
what is your choice ?
1)Add user
2)Show users
3)Search users(by id)
4)Search users by skills
5)Edit users info
6)Delete user
7)Report
8)Exit
'''
file_name= r"D:\AI Bootcamp_M Sharif\HWs\HW_W2\karvand-manager1\data\karvand.json"
folder = os.path.dirname(file_name)
try :
    with open(file_name , "r") as file :
        data = json.load(file)
except FileNotFoundError:
    data={
  "bootcamp": {
    "title": "Karvand Python",
    "year": 2026
  },
  "karvands": []
    
}
    os.makedirs(folder, exist_ok=True)

    with open(file_name, "w") as file:
        json.dump(data, file, indent=4)

def add_user(fullname, email, city, e_degree, e_field, skills):

    ids = []

    for i in range(len(data["karvands"])):
        if data["karvands"][i]["id"] != "":
            ids.append(int(data["karvands"][i]["id"]))

    if len(ids) == 0:
        new_id = 1
    else:
        new_id = max(ids) + 1

    new_user = {
        "id": new_id,
        "full_name": fullname,
        "email": email,
        "city": city,
        "education": {
            "degree": e_degree,
            "field": e_field
        },
        "skills": skills
    }
    data["karvands"].append(new_user)

    with open(file_name, "w") as file:
        json.dump(data, file, indent=4)

    return "Added successfully"

def show_users():
    if len(data["karvands"]) == 0:
        return "No users have been registered."
    result = ""
    for user in data["karvands"]:
        result += f"ID: {user['id']}\n"
        result += f"Full name: {user['full_name']}\n"
        result += f"Email: {user['email']}\n"
        result += f"City: {user['city']}\n"
        result += f"Degree: {user['education']['degree']}\n"
        result += f"Field: {user['education']['field']}\n"

        result += "Skills:\n"

        for skill in user["skills"]:
            result += f"   {skill['name']} - {skill['level']} - {skill['score']}\n"

        result += "-" * 40 + "\n"

    return result

while (True):
    choice = input(msg)
    if choice == "1":
        full_name = input ("Your full name : ")
        email = input ("Your email : ")
        city = input ("Your city : ")
        e_degree = input("Your education degree : ")
        e_field = input("Your education field : ")

        skills =[]
        while (True):
            s_name = input("Your skill name : ")
            s_level = input("Your skill level : ")
            s_score = int(input("Your skill score(0 to 100) : "))
            while s_score < 0 or s_score > 100:
                print("You must enter a value between 0 and 100.")
                s_score = int(input("Your skill score (0 to 100): "))
            skills.append({
            "name": s_name,
            "level": s_level,
            "score": s_score
            })

            answer = input("Do you want to add another skill? (y/n): ")

            if answer.lower() == "n":
                break
        
        print(add_user(
            full_name,
            email,
            city,
            e_degree,
            e_field,
            skills
        )) 

    elif choice == "2":
        print("here is your Users:")
        print(show_users())
        



    
    
                            






