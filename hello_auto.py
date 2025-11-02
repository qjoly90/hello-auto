name = input("Enter your name : ")
message = f"Welcome {name} , ready to automat the world !"

with open("welcome.txt","w",encoding="utf-8" ) as f:
    f.write(message)

print("Folder create with sucess")