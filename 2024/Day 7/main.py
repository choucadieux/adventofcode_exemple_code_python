# ---- Init data
results  : list = []   # list with the resultat
calcules : list = []   # list with the calcul
result_final :int = 0  # final number  

# ---- Read data
with open("data.txt", "r") as f:
    data = f.readlines()


# ---- Formating
for line in data :  # print all the line
    # Split data    
    result, calcul = line.split(":")
    
    ## add data in the list
    # results
    results.append(int(result))
    
    # calcul two solutions
    # with map
    calcul = calcul.split(" ")
    calcules.append(list(map(int, calcul[1::])))
    
    # or with the compression list
    #lst_int2 = [int(x) for x in calcul]


###########################################################
# PARTIE 1                                                #
###########################################################

# ---- Calcul all the possibility 

# 1. See all the line
for result, calcul in zip(results, calcules) :
    
    # --- all the combinaison
    combinaison_possible = 2**(len(calcul) - 1) 
    
    # 2. See all the combinaison 
    for N_combinaison in range(combinaison_possible) :
        
        # 3. Initialisation variable
        somme = calcul[0]
        
        for pos, value in enumerate(calcul[1::]):
            if N_combinaison % (2**(pos+1)) < (2**(pos+1))//2:
                somme += value
            else : 
                somme *= value
    
        # if the combinaison is good
        if somme == result :
            result_final += result
            break
        
print(result_final)


###########################################################
# PARTIE 2                                                #
###########################################################
result_final = 0
# 1. See all the line
for result, calcul in zip(results, calcules) :
    # --- all the combinaison
    combinaison_possible = 3**(len(calcul) - 1) 
    
    # 2. See all the combinaison 
    for N_combinaison in range(combinaison_possible) :
        
        # 3. Initialisation variable
        somme = calcul[0]
        
        for pos, value in enumerate(calcul[1::]):
            if N_combinaison % (3**(pos+1)) < (3**(pos+1))//3:
                somme += value
            elif N_combinaison % (3**(pos+1)) < 2*(3**(pos+1))//3:
                somme *= value
            else :
                somme = int(str(somme)+str(value))
        
        # if the combinaison is good
        if somme == result :
            result_final += result
            break
    
print(result_final)                