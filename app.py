import json  # noqa: F401
import os  # noqa: F401
msg = '''
what do you want to do?
1)Add user
2)Show users
3)Search users(by id)
4)Search users (by skills)
5)Edit users info
6)Delete user
7)Show Report
8)Exit
'''
file_name= r"D:\AI Bootcamp_M Sharif\HWs\HW_W2\karvand-manager1\data\karvand.json"
report_file = r"D:\AI Bootcamp_M Sharif\HWs\HW_W2\karvand-manager1\data\report.json"
folder = os.path.dirname(file_name)
def load_file():
    try :
        with open(file_name , "r") as file :
            data = json.load(file)
    except (FileNotFoundError , json.JSONDecodeError):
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
    return data


def add_user(fullname, email, city, e_degree, e_field, skills):

    ids = []
    for i in range(len(data["karvands"])):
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

def search_user_byId(id):
    result = ""
    for user in data['karvands']:
        if id == int(user["id"]):
            
                result += f"Full name: {user['full_name']}\n"
                result += f"Email: {user['email']}\n"
                result += f"City: {user['city']}\n"
                result += f"Degree: {user['education']['degree']}\n"
                result += f"Field: {user['education']['field']}\n"
                result += "Skills:\n"
                for skill in user["skills"]:
                    result += f"   {skill['name']} - {skill['level']} - {skill['score']}\n"

                return result
    else: 
        return "No such ID has been registered"

def search_user_bySkill(skill):
    users = []

    for user in data["karvands"]:
        for user_skill in user["skills"]:
            if skill.strip() == user_skill["name"]:
                users.append(user["full_name"])
    return users

def edit_user(id, answer, new_value):
    for user in data["karvands"]:
        if int(user["id"]) == id:

            if answer in ["1" , "email"]:
                user["email"] = new_value

            elif answer in ["2" , "city"]:
                user["city"] = new_value

            elif answer in ["3" , "degree"]:
                user["education"]["degree"] = new_value

            elif answer in ["4" , "field"]:
                user["education"]["field"] = new_value

            with open(file_name, "w") as file:
                json.dump(data, file, indent=4)

            return "User edited successfully"  

    #return "No such ID has been registered"

def delete_user(id):
    for user in data['karvands']:
        if id == int(user["id"]):
            data["karvands"].remove(user)
            with open(file_name, "w") as file:
                json.dump(data, file, indent=4)
            return "User deleted succesfully"

    return "No such ID has been registered"

def report():
    count_skill = 0
    sum_score = 0
    cities = []
    unique_skills = set()
    data = load_file()
    for user in data['karvands']:
        count_skill += len(user["skills"])
        cities.append(user["city"])
        for skill in user["skills"]:
            sum_score += skill["score"]
            unique_skills.add(skill["name"])

    report = {
    "total_karvands" : len(data['karvands']),
    "total_skills" : count_skill,
    "average_skill_score": sum_score / count_skill if count_skill else 0,
    "cities" : cities,
    "unique_skills" : list(unique_skills)
    }
    os.makedirs(folder, exist_ok=True)

    with open(report_file, "w") as file:
        json.dump(report, file, indent=4)
    return report
    

data = load_file()
while (True):
    choice = input(msg).lower().strip()
    if choice in ["1" , "add" , "add user"]: #Add user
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
            "name": s_name.lower(),
            "level": s_level.lower(),
            "score": s_score
            })

            answer = input("Do you want to add another skill? (y/n): ")

            if answer.lower().strip() == "n":
                break
        
        print(add_user(
            full_name.lower(),
            email.lower(),
            city.lower(),
            e_degree.lower(),
            e_field.lower(),
            skills,
        )) 

    elif choice in ["2" , "show" , "show users"]: #Show users
        if data["karvands"] :  
            print(show_users())
        else :
            print("No users found.")
        
    elif choice in ["3" , "search user by id" , "search by id"]: #Serash user by ID
        if data["karvands"] :
            id = int(input("Enter ID : "))
            print(search_user_byId(id))
        else :
            print("No users found.")
        
    elif choice in ["4" , "search user by skill" , "search by skill"]: #Serash users by skill
        if data["karvands"] :
            skill = input("Enter skill:")
            users = search_user_bySkill(skill)
            if users :
                print(f"Name(s) : {' and '.join(users)}")
            else :
                print("No user have this skill")
        else :
            print("No users found.")
        
    elif choice in ["5" , "edit" , "edit user"]: #Edit user
        if data["karvands"] :
            id = int(input("Enter ID: "))
            result = search_user_byId(id)
            if result != "No such ID has been registered" :
                print (result)
                answer =input ("Which field do you want to edit ?(Email(1) / City(2) /Education Degree(3) /Education Field(4) ) ")
                new_value = input("Enter new value: ")
                print(f"\n {edit_user(id,answer.lower(),new_value.lower())} \n")
                print(search_user_byId(id))
            else :
                print(result)
        else :
            print("No users found.")

    elif choice in ["6" , "delete" , "delete user"]: #Delete user
        if data["karvands"] :
            id = int(input("Enter ID: "))
            print(delete_user(id))
        else :
            print("No users found.")
        
    elif choice in ["7" , "report" , "show report"]: # Show report
        if data["karvands"] :
            print(report())
        else :
            print("No users found.")

    elif choice in ["8" , "exit"]:
        print("Exiting app...")
        break
              
            
        
        



    
    
                            






