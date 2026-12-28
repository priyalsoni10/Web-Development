def add(firstName :str | list[int,int,str]|None ,lastName:str= None): # type hinting me | ka use krke multiple types specify kr skte h
    # firstName.append("Hello") # list or string dono ke function use kr skte h
    # firstName.capitalize()
    if (firstName!=None):
          firstName.capitalize()
          return firstName + " "+ lastName

firstName = 66
lastName = "Gates" 
# fullName = add(firstName.capitalize(),lastName)
fullName = add(firstName,lastName)
print(fullName)