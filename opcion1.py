file_student = []


def enter_student():
    ask1 = True
    while ask1:
        try:
            id = int(input("Enter student id: "))
            if id < 0:
                print("Error:please enter a positive value")
            else:
                ask1 = False
        except ValueError:
            print("Error: plesea enter a valid enteger")

    name_student = input("Enter student name: ")
    ask = True
    while ask:
        try:
            age = int(input("Enter student age: "))
            if age < 0:
                print("Error: please enter a positive value")
            else:
                ask = False
        except ValueError:
            print("Error:plese enter a valid enteger")

    course = input("Enter the student course: ")
    state = input("Enter the student state activo / inactivo: ")

    date = {
        "id": id,
        "name": name_student,
        "age": age,
        "course": course,
        "state": state
    }
    file_student.append(date)
    return date


def student_question():
    for date in file_student:
        print(
            f"name:{date['name']}|age:{date['age']}|course:{date['course']}|state:{date['state']}")


def search_student(busqueda, file_student):
    if not file_student:
        print("no existe")
        return True
   
    for date in file_student:
      if date["name"] == busqueda or str(date["id"]) == busqueda:
            print(
                f"id:{date['id']}|name:{date['name']}|age:{date['age']}|course:{date['course']}|state:{date['state']}")
            return False



def eliminate_student(name, file_student):
    for date in file_student:
        if date['name'] == name:
            file_student.remove(date)
            print("eliminated student")


def menu(): print("1. file student | 2. show student | 3. search_student | 4. eliminate_student ")