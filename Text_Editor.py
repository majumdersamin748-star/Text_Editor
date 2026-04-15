def text_editor():
    print("Welcome to text editor!")
    filename=input(("Create a new file or open an existing file: "))
    try:
        with open(filename,"r") as file:
            content=file.read()
            print("---Current File---")
            print(content)
    except FileNotFoundError:
        print("No file found.Starting Fresh")
        content=""
    
    print("Type your text below")
    new_line=[]
    while True:
        line=input()
        if line.strip().upper()=="SAVE":
            break
        new_line.append(line)
    
    updated_content=content+"/n".join(new_line)

    with open(filename,"w") as file:
        file.write(updated_content)
        print(f"Filename {filename} saved successfully")

if __name__=="__main__":
    text_editor()



