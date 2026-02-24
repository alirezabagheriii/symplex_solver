from tkinter import *
import numpy as np
from scipy.optimize import linprog
import ast


root = Tk()

root.geometry('700x600')

root.title('simplex solver')

choosed = StringVar()

choosed.set('choose the type of the problem ')

problem_Menu =OptionMenu(root, choosed ,'Maximization' ,'Minimization' )


problem_Menu.pack()


Function_Label = Label(root, text = '\n Please Insert The Coefficient of Function As A List').pack()


Function_Coefficient_Entry = Entry(root)

Function_Coefficient_Entry.pack()

Constraints_Inequalities_Label = Label(root , text = '\nPlease Insert The Coefficients of Inequalities Constrains As A List').pack()

Constraints_Inequalities_Entry = Entry(root)

Constraints_Inequalities_Entry.pack()


Right_numbers = Label(root, text = '\n Please Enter The Right Sides Numbers As A List\n Notice : After the Problem Transformed In Standard Model').pack()

Right_Numbers_Entry = Entry(root)

Right_Numbers_Entry.pack()


Equation_Coeffcients_Consttraints_Label = Label( root ,text = "\n Please Insert the Coefficient Of Equation As A List \n Notice : If You Dont Have A Equation Constraints just Leave The Entries Empty").pack()

Equation_Coeffcients_Consttraints_Entry = Entry(root)

Equation_Coeffcients_Consttraints_Entry.pack()

Equation_Value_Consttraints_Label = Label(root , text = '\n Please insert The Value Of Equastion Constraints As A List \n Notice : If You Dont Have A Equation Constraints just Leave The Entries Empty').pack()


Equation_Value_Consttraints_Entry = Entry(root)

Equation_Value_Consttraints_Entry.pack()


obj = [] 

lhs = [] 

rhs = []

bnd = [(0,float('inf')),(0,float('inf'))]




optimization = 0

def save() :

    global obj_1 , lhs_1 , rhs_1, lhs_eq_1, rhs_eq_1

    obj_1 = (Function_Coefficient_Entry.get())
    
    lhs_1= (Constraints_Inequalities_Entry.get())

    rhs_1 = (Right_Numbers_Entry.get())
    
    lhs_eq_1 = (Equation_Coeffcients_Consttraints_Entry.get())

    rhs_eq_1 = (Equation_Value_Consttraints_Entry.get())

    type_change()

    
def type_change():

    global obj , lhs , rhs ,lhs_eq , rhs_eq

    obj = (ast.literal_eval(obj_1))                             
    
    lhs = (ast.literal_eval(lhs_1))

    rhs = (ast.literal_eval(rhs_1)) 


    if choosed.get() == 'Maximization':
        obj_ex = []
        for num in obj :
            obj_ex.append((-1)*num) 
            obj = obj_ex
    try:
        lhs_eq = (ast.literal_eval(Equation_Coeffcients_Consttraints_Entry.get()))

        rhs_eq = (ast.literal_eval(Equation_Value_Consttraints_Entry.get()))

    except:
        procces_2()

    procces()



def procces() :

    optimization = linprog(c = obj,
                    A_ub = lhs,
                    b_ub = rhs,
                    bounds = bnd,
                    A_eq = lhs_eq,
                    b_eq = rhs_eq,               
                    method = 'simplex')

    global Result_Label,Result_X_Label

    Result_Label = Label(root , text = 'The Value of Function is : \n {}'.format(optimization.fun))
    Result_Label.pack()

    Result_X_Label = Label(root , text = 'And Values of decision Variables Are : \n {}'.format(optimization.x))
    Result_X_Label.pack()





def procces_2() :
    optimization = linprog(c = obj,
                       A_ub = lhs,
                       b_ub = rhs,
                       bounds = bnd,                       
                       method = 'simplex')

    global Result_Label,Result_X_Label

    Result_Label = Label(root , text = 'The Value of Function is : \n {}'.format((-1) * optimization.fun))
    Result_Label.pack()

    Result_X_Label = Label(root , text = 'And Values of decision Variables Are : \n {}'.format(optimization.x))
    Result_X_Label.pack()


def My_Delete():
    Result_Label.destroy()
    Result_X_Label.destroy()






Calculate_Button = Button(root , text = 'Calculate' , bg = 'green', command = save).pack()

Delete_Button = Button(root , text = 'delete', bg = "red", command = My_Delete ).pack()












root.mainloop()


