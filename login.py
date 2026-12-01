users={
    "admin1":{
        "password":"admin123",
        "role":"Admin"
    },
    "manager1":{
        "password":"manager123",
        "role":"Manager",
    },
    "employee1":{
        "password":"employee123",
        "role":"Employee"
    }
}
username=input("Enter username:")
password=input("Enter password:")
requested_role=input("Enter role:").capitalize()
if username in users:
    user_data=users[username]
    if password == user_data["password"]:
        if requested_role == user_data["role"]:
            print("\n Login Successfull!")
            print("Welcome",username)
            if user_data["role"]=="Admin":
              print("Full Access Granted")
            elif user_data["role"]=="Manager":
             print("Team and Employee Access Granted")
            elif user_data["role"]=="Employee":
             print("Own Employee Details Access Granted")
        else:
            print("Access Denied:Role Mismatch")
    else:
       print("Invalid Password")
else:   
   print("User Not Found")


