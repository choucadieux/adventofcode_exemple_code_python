##############################################################################
# PART 1                                                                     #
##############################################################################

# ---- Variable initialisation
str_data   : str   = ""       # data brut file  
liste_data : list  = list()   # data in the file of the brut file 
data_disque : list = list()   # data in the disque
space : bool       = False   # if the data is the space or data



# ---- Get data
with open("data.txt", "r") as f:
    str_data = f.read()

# ---- Formating data
# pass to '2333133121414131402' at ['2', '3', '3', '3', '1', '3', '3', '1', '2', '1', '4', '1', '4', '1', '3', '1', '4', '0', '2']
liste_data = list(str_data)
liste_ouput = list()

# ---- Start processing

# Step 1 : Code formatage 
for num, data in enumerate(liste_data) :
    tmp = [num//2] if num % 2 == 0 else [None]
    tmp = tmp * int(data)
    liste_ouput += tmp
        
# Step 2 : Processing
for i, j in enumerate(liste_ouput):
    if j == None :
        while(liste_ouput[-1] == None): # --- Supp when the last data is None
            del(liste_ouput[-1])
        liste_ouput[i] = liste_ouput[-1]
        del(liste_ouput[-1])

# Step 3 : Calcul bloc
sum_1 = 0
for k, v in enumerate(liste_ouput):
    sum_1 += k*v
    
# ---- Output
with open("Result.txt", "w") as f:
    f.write(str(liste_ouput))

print(f"Result 1 :  {sum_1}")


## --- Part Two ---
# ---- Variable initialisation
str_data   : str   = ""       # data brut file  
liste_data : list  = list()   # data in the file of the brut file 
data_disque : list = list()   # data in the disque
space : bool       = False   # if the data is the space or data



# ---- Get data
with open("data.txt", "r") as f:
    str_data = f.read()

# ---- Formating data
# pass to '2333133121414131402' at ['2', '3', '3', '3', '1', '3', '3', '1', '2', '1', '4', '1', '4', '1', '3', '1', '4', '0', '2']
liste_data = list(str_data)
liste_ouput = list()

# ---- Start processing

# Step 1 : Code formatage 
for num, data in enumerate(liste_data) :
    tmp = [num//2] if num % 2 == 0 else [None]
    tmp = tmp * int(data)
    liste_ouput += tmp

# Step 2 : formating
pos_pointeur = 0
posit_end   = len(liste_data) - 1

# Step 2 : Processing
while pos_pointeur < posit_end:
    if liste_ouput[pos_pointeur] == None :
        # Place calcul
        start = pos_pointeur
        end   = pos_pointeur + 1
        while liste_ouput[end] == None :
            end += 1
        
        while data[posit_end] == None : 
            posit_end -= 1
           
    pos_pointeur += 1
        

    
    
    

print(liste_ouput)
print(liste_data)