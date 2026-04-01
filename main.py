import opcion1

running = True
#main loop of the application
while running :
      opcion1.menu() #shows available options
      option = input("selec an option: ")
      if option == "1":
       opcion1.enter_student()
      elif option == "2":
       opcion1.student_question()
      elif option == "3":
       
       opcion1.search_student(busqueda)
      elif option =="4":
         busqueda = input("Buscar estudiante: ")
         opcion1.eliminate_student(busqueda)
      else:
         print("Opción no valida")
         running = False
         print ("exit system")  
         break

