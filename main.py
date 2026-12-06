########################################################
# Task W10_3
# Developer Juuso Reunamo
# Date 2026-12-6
########################################################

import sys

def readValueFile(Pfilename:str, Pcontent:list[int]):
    with open(Pfilename, "r", encoding="utf-8") as file:
        for line in file:
            try:
                if (len(line.strip()) > 0):
                    Pcontent.append(int(line.rstrip()))
            except ValueError:
                print (f"line \"{line}\" in \"{Pfilename}\" is not convertible to integer skipping")
                continue
    return None

def showValues(PvalueList:list[int])->str:
    resultString = str(PvalueList[0])
    for i in range(1, len(PvalueList)):
        resultString += ", ".join(str(PvalueList[i]))
    return resultString

def bubbleSort(PvalueList:list[int], Pasc:bool = True)->None:
    for i in range(len(PvalueList) - 1):
        swapped = False
        for j in range((len(PvalueList)- i - 1)):
            if (Pasc == True):
                if (PvalueList[j] > PvalueList[j + 1]):
                    PvalueList[j], PvalueList[j + 1] = PvalueList[j + 1], PvalueList[j]
                    swapped = True
            elif (Pasc == False):
                if (PvalueList[j] < PvalueList[j + 1]):
                    PvalueList[j], PvalueList[j + 1] = PvalueList[j - 1], PvalueList[j]
                    swapped = True
        if (swapped == False):
            break
    return None

def main():
    valueList:list[int] = []
    print ("Program starting.")
    try:
        if (len(sys.argv) <2):
            filename = input("Insert filename: ")
        else:
            filename = sys.argv[1]
        readValueFile(filename, valueList)
        print (f"Raw \'{filename}\' {(", ".join(map(str,valueList)))}")
        bubbleSort(valueList)
        print (f"Ascending \'{filename}\' {(", ".join(map(str,valueList)))}")
        bubbleSort(valueList, False)
        print (f"Descending \'{filename}\' {(", ".join(map(str,valueList)))}")
    except KeyboardInterrupt:
        print ("Keyboard interrupt exiting...")
    valueList.clear()
    print ("Program ending.")
    return None

if __name__ == "__main__":
    main()