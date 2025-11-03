from tkinter import *
#définition de la fonctoin calculate
def calculate():
    try:
        resultat=eval(entry.get())
        entry.delete(0,END)
        entry.insert(0,resultat)
    except:
        entry.delete(0,END)
        entry.insert(0,"Error")
#définition de la fonction clear
def clear():
    entry.delete(0,END)
 #initialisation de la fenêtre principale
root = Tk()
root.title("ma calco perso")#titre de la fenêtre
root.resizable(False,False)#permet que la fenêtre ne soit pas redimensionnable
#création du champ d'entrée 
entry= Entry( root ,width = 30 , borderwidth=5)#champ d'entrée
entry.pack(side = TOP , padx = 10 , pady =10 )
#création des boutons de la calculatrice
buttons = [
  "1","2","3","+",
    "4","5","6","-",   
    "7","8","9","*",
    "0",".","=","/",
    "Effacer","Quitter"
] 
#crétion d'un cadre pour les boutons
button_frame = Frame(root)#conteneur destinées à organiser les boutons
button_frame.pack(side = TOP, padx=10, pady=10)
r=0
c=0
#boucle de création des boutons 
for button in buttons:
    if button == "=":
        cmd=calculate
    elif button == "Effacer":
        cmd=clear
    elif button == "Quitter":
        cmd=root.quit
    else:
        cmd=lambda x = button: entry.insert(END,x)
    Button(button_frame,text=button , width=7,height= 3, command =cmd).grid(row=r,column=c,padx=5,pady=5)
    c+=1
    if c>3:
      c=0
      r+=1
root.mainloop()
