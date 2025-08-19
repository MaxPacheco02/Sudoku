from tkinter import *
import random
import copy
verbose = False
sMat = []
eMat = []
posVals = []
availableCells=[]

# Initialize the Sudoku Solution 2D list called sudokuMat.
def initSudoku():
    global sMat
    sMat = []
    for _ in range(9):
        sMat.append([0, 0, 0, 0, 0, 0, 0, 0, 0])

# Initialize a list containing all the positions of available cells.
# This is useful because this way, the algorithm to select a cell where a new value will be added will only choose the empty cells.
def initAvailableCells():
    global availableCells
    for i in range(9):
        for j in range(9):
            availableCells.append([i,j])

# Print the 2D list with the Sudoku Solution.
# This function is very useful for the programmer to get a simpler idea of how the Sudoku looks without needing to represent it using TKinter.
def _printSMat():
    global sMat
    for i in range(9):
        for j in range(9):
            print(sMat[i][j], end="  ")
            if j == 2 or j == 5:
                print("|  ", end="")
        print()
        if i == 2 or i == 5:
            print("--------------------------------")
    print()

# Initialize the 3D list called posVals, containing all the possible solutions a cell can have with the given values.
def initPosVals():
    global posVals
    posVals = []
    for _ in range(9):
        newRow = []
        posVals.append(newRow)
        for _ in range(9):
            newRowColumn = []
            newRow.append([1, 2, 3, 4, 5, 6, 7, 8, 9])

# Fill the TKinter grid with the values from sMat.
def initEMat():
    global eMat
    global sMat
    for i in range(9):
        for j in range(9):
            eMat[i][j].delete(0, END)
            if sMat[i][j] != 0:
                eMat[i][j].insert(0, sMat[i][j])
                eMat[i][j].config(state=DISABLED)
            eMat[i][j].bind('<KeyRelease>', testEntry)

# Evaluate if an entry is suitable for the solution. If it is, its value will be added to the sMat 2D solution list and its cell in the TKinter grid won't be editable anymore, as it is already correct and to avoid error; else, its cell will turn red to let the user know the value is not correct.
def testEntry(event):
    global sMat
    global eMat
    global posVals
    for i in range(9):
        for j in range(9):
            if sMat[i][j]==0 and eMat[i][j].get()  != '':
                dif = int(eMat[i][j].get())
                if dif in posVals[i][j]:
                    if len(posVals[i][j]) == 1:
                        sMat[i][j]=dif
                        modPossibleValues(i,j,dif)
                        eMat[i][j].config(state=DISABLED)
                    else:
                        eMat[i][j].config(bg="#D4E5F7")
                else:
                    eMat[i][j].config(bg="red")
            else:
                eMat[i][j].config(bg="#FFFFFF")
    if testForWin():
        for p in range(9):
            for q in range(9):
                eMat[p][q].config(bg="green",state=NORMAL)
                title.config(text="¡Felicidades, completaste el Sudoku!")

# Function to identify if the sudoku is solved.
def testForWin():
    for i in range(9):
        for j in range(9):
            if sMat[i][j]==0:
                return False
    return True

# Function that prints the 3d list containing all the possible solutions any cell can have. It is very useful for the programmer to clearly visualize bugs if any.
def _printPosVals(mat):
    for a in range(9):
        lastPosIndex = [0, 0, 0, 0, 0, 0, 0, 0, 0]
        for c in range(3):
            print("[", end="")
            for b in range(9):
                out = " ["
                if len(mat[a][b]) > (lastPosIndex[b]) and mat[a][b][lastPosIndex[b]] == (3 * c + 1):
                    out += str(mat[a][b][lastPosIndex[b]])
                    lastPosIndex[b] += 1
                else:
                    out += " "
                counter = 1
                while counter < 3:
                    if len(mat[a][b]) > (lastPosIndex[b]) and mat[a][b][lastPosIndex[b]] == (
                            3 * c + counter + 1):
                        out += " " + str(mat[a][b][lastPosIndex[b]])
                        lastPosIndex[b] += 1
                    else:
                        out += "  "
                    counter += 1
                print(out, end="] ")
            print("]")
        print()

# Function to know if there's a cell in the posVals list that has no solution, which would be an error. However, not always necessarily a programming, but sometimes an unavoidable algorithmic error.
def emptyPosVal():
    global posVals
    for i in range(9):
        for j in range(9):
            if len(posVals[i][j])==0:
                return True
    return False

# Function to fill the sudoku list with random values in random positions.
def addVal():
    global sMat
    global posVals
    global availableCells
    pos = round(random.random() * (len(availableCells)-1))
    i=availableCells[pos][0]
    j=availableCells[pos][1]
    good=False
    while not good:
        tempSMat=copy.deepcopy(sMat)
        tempPosVals=copy.deepcopy(posVals)
        tempAvailableCells=copy.deepcopy(availableCells)
        if len(posVals[i][j])>0:
          e = posVals[i][j][round(random.random() * (len(posVals[i][j]) - 1))]
          sMat[i][j] = e
          modPossibleValues(i, j, e)
        if emptyPosVal():
            #print("HAY UN ERROR, REINTENTANDO: ")
            sMat=copy.deepcopy(tempSMat)
            posVals=copy.deepcopy(tempPosVals)
            availableCells=copy.deepcopy(tempAvailableCells)
            if e in posVals[i][j]:
                posVals[i][j].remove(e)
        else:
            good=True
    availableCells.remove(availableCells[pos])

# Function to modify the posVals list everytime a cell or a posVals element is modified.
def modPossibleValues(i, j, e):
    global posVals
    global sMat
    posVals[i][j] = [e]
    goodMod=True
    # delete "e" from possible values in the whole column
    for m in range(9):
        if m != i:
            if e in posVals[m][j]:
                posVals[m][j].remove(e)
                if len(posVals[m][j])==0:
                    goodMod=goodMod and False
                searchUniqueForAll()

    # delete "e" from possible values in the whole row
    for n in range(9):
        if n != j:
            if e in posVals[i][n]:
                posVals[i][n].remove(e)
                if len(posVals[i][n])==0:
                    goodMod=goodMod and False
                searchUniqueForAll()

    # delete "e" from possible values in the 3x3 squared group the cell [i,j] belongs
    minIGroup = i // 3
    iAdder = [0, 1, 2]
    iAdder.remove(i % 3)
    minJGroup = j // 3
    jAdder = [0, 1, 2]
    jAdder.remove(j % 3)
    for a in iAdder:
        for b in jAdder:
            if e in posVals[minIGroup * 3 + a][minJGroup * 3 + b]:
                posVals[minIGroup * 3 + a][minJGroup * 3 + b].remove(e)
                if len(posVals[minIGroup * 3 + a][minJGroup * 3 + b])==0:
                    goodMod=goodMod and False
                searchUniqueForAll()
    return goodMod

# Function to determine whether a cell is the only one with a possible solution in its row, column, or 3x3 subgroup.
def uniqueProperties(i, j):
    global posVals
    # search for the cell [i,j] being the only one with a unique solution in its column
    for p in posVals[i][j]:
        only = True
        uniqueNum = p
        for m in range(9):
            if m != i and posVals[m][j] != 0:
                if p in posVals[m][j]:
                    only = False
        if only:
            return True, uniqueNum
    # search for the cell [i,j] being the only one with a unique solution in its row
    for q in posVals[i][j]:
        only = True
        uniqueNum = q
        for n in range(9):
            if n != j and posVals[i][n] != 0:
                if q in posVals[i][n]:
                    only = False
        if only:
            return True, uniqueNum
    # search the cell [i,j] being the only one with a unique solution in the 3x3 squared group the cell [i,j] belongs
    minIGroup = i // 3
    iAdder = [0, 1, 2]
    minJGroup = j // 3
    jAdder = [0, 1, 2]
    for k in posVals[i][j]:
        if k != 0:
            only = True
            uniqueNum = k
            for a in iAdder:
                for b in jAdder:
                    if k in posVals[minIGroup * 3 + a][minJGroup * 3 + b] and ((minIGroup * 3 + a) != i \
                                                                               or minJGroup * 3 + b != j):
                        only = False
            if only:
                return True, uniqueNum
    return False, -1

# Find unique solutions for all the cells in the matrix
def searchUniqueForAll():
    searchUniqueGroups()
    for i in range(9):
        for j in range(9):
            unique = uniqueProperties(i, j)
            if unique[0]:
                modPossibleValues(i, j, unique[1])

# Search for "unique" grouping solution on every row, column and 3x3 group
def searchUniqueGroups():
    global posVals
    #Search in every row if there's a group that repeats.
    maxLen=-1
    for i in range(9):
        for j in range(9):
            uniqueGroup=posVals[i][j]
            uniqueGroupIndexes=[j]
            for k in range(9):
                if len(posVals[i][k])>maxLen:
                    maxLen=len(posVals[i][k])
                if j!=k:
                    if posVals[i][j]==posVals[i][k]:
                        uniqueGroupIndexes.append(k)
            if len(uniqueGroupIndexes)==len(posVals[i][j]) and len(uniqueGroupIndexes)<maxLen:
                modPossibleValuesGroup(i,uniqueGroupIndexes,uniqueGroup,1)
    #Search in every column if there's a group that repeats.
    maxLen=-1
    for i in range(9):
        for j in range(9):
            uniqueGroup=posVals[i][j]
            uniqueGroupIndexes=[i]
            for k in range(9):
                if i!=k:
                    if len(posVals[k][j])>maxLen:
                        maxLen=len(posVals[k][j])
                    if posVals[i][j]==posVals[k][j]:
                        uniqueGroupIndexes.append(k)
            if len(uniqueGroupIndexes)==len(posVals[i][j]) and len(uniqueGroupIndexes)<maxLen:
                modPossibleValuesGroup(j,uniqueGroupIndexes,uniqueGroup,0)
    #Search in every 3x3 subgroup if there's a possible solutions group that repeats.
    maxLen=-1
    for i in range(3):
        for j in range(3):
            for sI in range(3):
                for sJ in range(3):
                    uniqueGroup=posVals[3*i+sI][3*j+sJ]
                    uniqueGroupIndexes=[[3*i+sI,3*j+sJ]]
                    for tI in range(3):
                        for tJ in range(3):
                            if len(posVals[3*i+sI][3*j+sJ])>maxLen:
                                maxLen=len(posVals[3*i+sI][3*j+sJ])
                            if tI!=sI or tJ!=sJ:
                                if posVals[3*i+sI][3*j+sJ]==posVals[3*i+tI][3*j+tJ]:
                                    uniqueGroupIndexes.append([3*i+tI,3*j+tJ])
                    if len(uniqueGroupIndexes) == len(posVals[3*i+sI][3*j+sJ]) and (len(uniqueGroupIndexes)<maxLen):
                        modPossibleValuesGroup(-1, uniqueGroupIndexes, uniqueGroup, 2)

# Modify possible group values on a specific column, row, or 3x3 group
def modPossibleValuesGroup(staticIndex,indexes,group,ax):
    global posVals
    if ax == 0:
        for k in group:
            for i in range(9):
                if i not in indexes:
                    if k in posVals[i][staticIndex]:
                        posVals[i][staticIndex].remove(k)
    elif ax==1:
        for k in group:
            for j in range(9):
                if j not in indexes:
                    if k in posVals[staticIndex][j]:
                        posVals[staticIndex][j].remove(k)
    else:
        iMin=indexes[0][0]//3
        jMin=indexes[0][1]//3
        for k in group:
            for i in range(3*iMin,3*iMin+3):
                for j in range(3*jMin,3*jMin+3):
                    if [i,j] not in indexes:
                        if k in posVals[i][j]:
                            posVals[i][j].remove(k)

#Initialize the TKinter interface.
root = Tk()
title = Label(root, text="Sudoku Project")
title.grid(row=0, column=0, columnspan=9)

# Initialize the TKinter grid
eMat = []
for i in range(9):
    tempMat = []
    eMat.append(tempMat)
    for j in range(9):
        color = "#FFFFFF"
        pX = 0
        pY = 0
        if i == 2 or i == 5:
            pY += 4
        if j == 2 or j == 5:
            pX += 4
        tempE = Entry(root, width=3, borderwidth=1, justify="center", bg=color)
        tempE.grid(row=i + 1, column=j, ipady=4, padx=(0, pX), pady=(0, pY))
        tempMat.append(tempE)

#Call every initializing function
initSudoku()
initPosVals()
initAvailableCells()

# Ask the user for the difficulty level
difficulty = int(input("Especificar nivel de dificultad: \n0=Super fácil\n1=Fácil\n2=Medio\n"))
if difficulty == 0:
    startingValues = 70
elif difficulty == 1:
    startingValues = 50
elif difficulty == 2:
    startingValues = 40
else:
    print("Nivel no disponible")
    quit()

# Fill the sudoku with a number of cells depending on its difficulty
def startAll():
    for _ in range(startingValues):
        addVal()

# Call the cell filling function.
startAll()

# Print the sMat and posVals lists (for the programmers)
if verbose:
  _printSMat()
  _printPosVals(posVals)

# Finally, initialize the TKinter with real values and keep looping to wait for new entries.
initEMat()
root.mainloop()