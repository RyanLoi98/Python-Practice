import sys
import random
import time

"""
Python Practice to prove recent project/assignment experience. Program written in Python that generates a size N * N (N is an integer > 0 selected by the
user via command line argument) table (2D array) filled with random numbers (from 0-9). The user can then pick a
number and the program will tell the user how many times it occurred in the table and where it was located. The
program will also output a log file of the programs usage.

PLEASE NOTE: if the code looks suboptimal in some areas like using multiple loops, writing to the file then reading from it to 
               print to the terminal instead of printing to the terminal directly, this was by design. The reason why was because I 
               wanted to prove I had the skills to read to the file, write to the file, utilize loops, conditionals etc. All in a simple
               program and this was the only way to do pretty much everything in a simple program/scope. The goal here was not for extreme
               efficiency, it was instead to show proficiency over the language rather than optimization. For demonstration of optimization
               I have completed over 150 Leet Code questions that better show my ability to optimize run time and memory allocation.


@date (dd / mm / yr): 15/11/25
@author Ryan Loi
"""


"""
Logging function that will write or read from a file depending on what mode is used

@param table: 2D array/table of random numbers from 0-9
@param N: N*N size of the array/table (number of rows and columns)
@param mode: an integer parameter controlling how the function operates:
             1 = first time logging so it creates a new file and write the table to it
             2 = appending user's digit choice
             3 = appending location of where user's digit occurs into the end of the file 
             4 = writes how many times the user's digit occurs 
             5 = appends the statistics of the user's digit's occurrence in the table to the file
             6 = reads everything in a file from a specified file position then output to the terminal.
@param offset: position in the file for reading or writing to commence
@param text: what to write to the file
@param counter: an integer counter of how many times the user's digit occurs
@param dRow: an integer of what row the user's digit occurs in
@param dCol: an integer of what column the user's digit occurs in
@param stat: a double containing the frequency in percent of how many times the user's digit occurs in the table
@return: position of the file pointer in the file
"""
def logFile(table, N, mode, offset, text, counter, dRow, dCol, stat):

    # mode 1 = first time logging so it will create a new file and writes the table to it
    if mode == 1:
        with open("python_practice.log", "w") as outFile:
            for row in range(N):
                for col in range(N):
                    outFile.write(f" {table[row][col]}")
                outFile.write("\n")

            lastPos = outFile.tell()
            return lastPos

    # mode 2 = appending user's digit choice
    elif mode == 2:
        with open("python_practice.log", "a") as outFile:
            outFile.write(f"\nThe user's digit choice is: {text}\n")
            lastPos = outFile.tell()
            return lastPos

    # mode 3 = append location of user digit
    elif mode == 3:
        with open("python_practice.log", "a") as outFile:
            outFile.write(f"{counter}. In ({dRow},{dCol}) \n")
            lastPos = outFile.tell()
            return lastPos

    # mode 4 = writes how many times digit occurs
    elif mode == 4:
        iDigit = int(text)
        with open("python_practice.log", "a") as outFile:
            outFile.write(f"Digit {iDigit} occurs {counter} times: \n")
            lastPos = outFile.tell()
            return lastPos

    # mode 5 = statistics
    elif mode == 5:
        iDigit = int(text)
        with open("python_practice.log", "a") as outFile:
            outFile.write(f"The digit {iDigit} is {stat:.2f} % of the matrix/table\n\n")
            lastPos = outFile.tell()
            return lastPos

    # mode 6 = read file from offset
    elif mode == 6:
        try:
            with open("python_practice.log", "r") as inFile:
                inFile.seek(offset)

                data = inFile.read()
                print(data, end="")

                lastPos = inFile.tell()
                return lastPos

        except:
            print("Error: Unable to open file for reading")
            sys.exit(1)

    print("Error: log function was not able to read or write!")
    sys.exit(1)


"""
A function that generates a random integer between n and m inclusive.
"""
def randomNum(n, m):
    return random.randint(n, m)


"""
Initialize function which will take in a 2D array table and fill it with random numbers 0–9.
"""
def initialize(table, N):

    for row in range(N):
        for col in range(N):
            table[row][col] = randomNum(0, 9)

    return 0


"""
Function that displays stats of how many times a digit occurs in the table.
@param table: 2D array/table of random numbers from 0-9
@param N: N*N size of the array/table (number of rows and columns)
@param readPosition: long integer position in the file we want to read from
@param counter: integer counter of how many times the user selected digit occurs in the table/2D array
@param cDigit: the string version of the digit the user selected to search the table for
@return: 0 when the function executes successfully
"""
def displayStats(table, N, readPosition, counter, cDigit):
    #convert N into a double then calculate the percentage (with decimals) of how many times the digit occurred in the
    #table/2D array
    fN = float(N)
    stat = (counter / (fN * fN)) * 100
    
    #log the result to the file, arguments(table, N - table dimensions, 5- mode, 0 - offset (not needed for this mode),
    #cDigit - digit user chose, 0 - row, 0 - col, stat)
    logFile(table, N, 5, 0, cDigit, 0, 0, 0, stat)

    #read file with everything we have so far to terminal, arguments(table, N - table dimensions, 6- mode,
    #readPosition - offset, "" - text (not needed for this mode), 0 - row, 0 - col, 0.0-stat(not needed for this mode))
    logFile(table, N, 6, readPosition, "0", 0, 0, 0, 0.0)

    return 0


"""
Function that searches the 2D array/table for the user's selected digit (from 0-9) and records its location and the
number of times it occurs.
@param table: 2D array/table of random numbers from 0-9
@param cDigit: pointer to the string version of the digit the user selected to search the table for
@param N: N*N size of the array/table (number of rows and columns)
@param readPosition: long integer position in the file we want to read from
@return: 0 when the function executes successfully
"""
def search(table, cDigit, N, readPosition):
    #counter to count the number of occurrences of the user selected digit in the table
    counter = 0
    # convert character of user's digit choice to int
    iDigit = int(cDigit)

    # count occurrences
    for row in range(N):
        for col in range(N):
            if table[row][col] == iDigit:
                counter += 1

    #write how many times it has occurred arguments(table, N- table dimensions, 4-mode, readPosition, cDigit -user digit,
    #counter, 0 - row (not needed in this mode), 0 - column (not needed in this mode), 0.0 - stat (not needed in this mode))
    logFile(table, N, 4, readPosition, cDigit, counter, 0, 0, 0.0)


    #looping through the rows and columns of the array and searching it for the user's chosen digit, then outputting its location to the file
    counter2 = 0
    for row in range(N):
        for col in range(N):
            if table[row][col] == iDigit:
                counter2 += 1
                #log the occurrence of the user's digit arguments (table, N dimension of table, 3 - mode, 0 - offset
                #(not needed for mode), "" - text (not needed for this mode), counter, row, col, 0.0 -stat (not needed for this mode)).
                logFile(table, N, 3, 0, "", counter2, row, col, 0.0)

    # get stats
    displayStats(table, N, readPosition, counter2, cDigit)

    return 0


"""
Main function that controls the operation of the program
@param argc: integer containing the number of command line arguments the program received
@param argv: a char array containing all of the command line arguments
@return: 0 if the program executed successfully
"""
def main():

    # seeding random generator with time
    random.seed(time.time())

    # command line arg check
    if len(sys.argv) == 1:
        print("Error: No command line arguments given, must enter an integer > 0 for table size")
        return 1

    if len(sys.argv) > 2:
        print("Too many command line arguments given, must enter one integer > 0 for table size")
        return 1
    
    # getting user input for table size 
    Nstr = sys.argv[1]

    # make sure the input is an int > 0
    if not Nstr.isdigit() or int(Nstr) <= 0:
        print("Error: argument for table size must be an integer > 0\n")
        return 1
    
    N = int(Nstr) # casting to int

    # create table N X N table, im technically wasting some processing time initializing it to all 0, but this is just to show I can do list comprehension
    table = [[0 for _ in range(N)] for _ in range(N)]

    # initialize table
    initialize(table, N)

    # print table to terminal
    for row in range(N):
        for col in range(N):
            print(f" {table[row][col]}", end="")
        print("")
    print("")

    #log the table to the file param: (table address, N, 1- mode, 0 - position (not used in this mode)
    #"" - text (not used in mode 1), 0 - counter (unused in this mode), 0 - row (unused in this mode), 0- column (unused
    # in this mode), 0.0 - stat (unused in this mode)
    lastPosition = logFile(table, N, 1, 0, "", 0, 0, 0, 0.0)

    # get user's number choice to prime the loop, and loop till the user enters "exit" to quit
    digit = input("Please enter a digit from 0-9 to search the table for (\"exit\" to quit): ").strip()
    print("")

    while digit != "exit":

        # validation
        if len(digit) != 1 or digit not in "0123456789":
            print("Error: invalid input, the digit can only be an integer from 0-9\n")
        else:
            #log user's digit choice arguments (table, N, 2 - mode, 0 - offset (not used in this mode), digit - text,\
            #0 - counter (not used in this mode), 0 - dRow (not used), 0 - dCol (not used), 0.0 - stat (not used))
            lastPosition = logFile(table, N, 2, 0, digit, 0, 0, 0, 0.0)

            # search array for user's number
            search(table, digit, N, lastPosition)

        #  get user's number choice again for the while loop
        digit = input("Please enter a digit from 0-9 to search the table for (\"exit\" to quit): ").strip()
        print("")

    return 0

# calling the main function to start the program!
main()