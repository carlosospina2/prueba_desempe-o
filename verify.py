def verifi_estado():
    notrue = True
    while notrue:
     try: 
        
        opcion = ("set status")
        if opcion == 1:
            return "activado" 
        
        elif opcion ==2:
            return "inactivo"
        
        else :
            print ()

     except ValueError:
          print ("valor no valido")     
    
        