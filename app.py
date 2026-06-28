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
  "karvands": [
    {
      "id":"",
      "full_name": "",
      "email": "",
      "city": "",
      "education": {
        "degree": "",
        "field": ""
      },
      "skills": [
        {
          "name": "",
          "level": "",
          "score": None
        }
      ]
    }
  ]
}
    os.makedirs(folder, exist_ok=True)

    with open(file_name, "w") as file:
        json.dump(data, file, indent=4)





