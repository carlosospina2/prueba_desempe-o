import opcion1

running = True
while running :
      opcion1.menu()
      option=input("selec an option: ") 
      if option == "1":
        opcion1.file_student()
      elif option == "2":
        opcion1.student_consult()
      elif option == "3":
        opcion1.search_student()
        busqueda = input(" ingrese un id o nombre del estudiante")   
    #elif option =="4"
      elif option =="5":
        save = opcion1

    
      elif option == "7":
        print ("exit sistem")  
      break

else:
    print("opcion invalide")      

