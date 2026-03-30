import os
os.system("cls")

class Tarea:
    def __init__(self, id, descripcion, fecha, prioridad, resuelto):
        self.id = id
        self.descripcion = descripcion
        self.fecha = fecha
        self.prioridad = prioridad
        self.resuelto = resuelto
    
    def imp(self):
        print(f"ID: {self.id} | {self.descripcion} | Fecha: {self.fecha} | Prioridad: {self.prioridad} | Resuelto: {"Resuelto" if self.resuelto else "No Resuelto"}")


def marc_comp(lista, idsec):
    if idsec > len(lista):
        print("ERROR")
    
    for t in lista:
        if t.id == idsec:
            print(f"Tarea {idsec} completada")
            t.resuelto = True

def mostrar_tar(lista, mos):
    trcomp = []
    trinc = []
    
    for t in lista:
        if t.resuelto == True:
            trcomp.append(t)
        else:
            trinc.append(t)
    
#    if mos == True:
#        for i in trcomp:
#            s
tareas = []
acum = 1
mostrar = True

while True:
    op = int(input("Que quieres hacer?\n 1.Agregar tarea\n 2.Mostrar tareas\n 3.Marcar completada\n 4.Salir\n ."))
#    os.system("cls")
    if op == 1:
        os.system("cls")
        id = acum
        descripcion = input("Describe tu tarea: ")
        fecha = input("Ponle una fecha: ")
        prioridad = input("Prioridad: ")
        resuelto = False
        
        nt = Tarea(id, descripcion, fecha, prioridad, resuelto)
        tareas.append(nt)
        print(tareas)
        acum+=1
    elif op == 2:
        os.system("cls")
        sel = int(input("Quieres ver:\n 1.Tareas completas\n 2.Tareas incompletas\n 3.Todas"))
        
        if sel == 1:
            mostrar = True
        elif sel == 2:
            mostrar = False
        elif sel == 3:
            mostrar = None
        
        mostrar_tar(tareas, sel)
        
    elif op == 3:
        os.system("cls")
        te = int(input("Elige una tarea:\n"))
        
        marc_comp(tareas, te)
        
    elif op == 4:
        os.system("cls")
        break
    else:
        os.system("cls")
        print("Elegi bien >:()")