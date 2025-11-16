# Python Practice
- date (dd / mm / yr): 15/11/25
- By Ryan Loi

A Program written in Python that generates a size N * N (N is an integer > 0 selected by the
user via command line argument) table (2D array) filled with random numbers (from 0-9). The user can then pick a
number and the program will tell the user: how many times it occurred in the table, the frequency (in percentage) it
occurred in the table, and where it was located. The program will also output a log file of the program's usage
(display the matrix/table, digit the user chose,how many times the digit occurred in the table, where the digit was
found in the table, and the percentage of the table it occupied).

The program also has error handling, where it checks if the command line argument was an integer > 0, because there is 
no point in generating 2D array of size 0. The program will also check if the user's digit was an integer from 0-9, as
the table will only be filled with randomly generated numbers from 0-9. The program is also capable of checking if the command line argument
or terminal inputs were valid integers and not alphabetical characters.


The search algorithm used is a simple loop where the program loops through all the rows and columns of the 2D array/table
and checks to see if the number in that location matches the user's search digit.



#### PLEASE NOTE: 
If the code looks suboptimal in some areas like using multiple loops, writing to the file then reading from it to print to the terminal instead of printing to the terminal directly, this was by design. The reason why was because I wanted to prove I had the skills to read to the file, write to the file, utilize loops, conditionals etc. All in a simple program and this was the only way to do pretty much everything in a simple program/scope. The goal here was not for extreme efficiency, it was instead to show proficiency over the language rather than optimization. For demonstration of optimization I have completed over 150 Leet Code questions that better show my ability to optimize run time and memory allocation.


# Program Operation

- To start the program from the python_practice.py file the user would need to:
  1) Open the terminal in the same directory and type: ```python3 python_practice.py [desired value for N]``` (where inside the square brackets you would select the integer size of the 2D array/table you desire, N must be >0)
  2) Then the program will continually loop asking for the user to input integers from 0-9 to search for within the table.
  To enter these numbers you would just enter a number and click enter on your keyboard, do not add spaces before or after the number itself.
  3) When finished you may quit the program by typing in "exit" into the terminal instead of a number to search for.
  4) Within the same folder where you store the program a log file called assign1.log will be generated, and this log file 
  will have the details about the program operation and may be opened by any text editor like nano for instance.
  

# Example Program Operation:

- in This example I will be using a command line argument of 3, meaning the 2D array/table will be 3x3 in size


```python3 python_practice.py 3```

(The program here will now begin outputting to the terminal, I will enter 3 for example to search the table for 3, then
I will finish off by entering exit to quit the program)
program output:
```
3 4 4
 
4 7 9

0 1 0

Please enter a digit from 0-9 to search the table for ("exit" to quit the program): 3

Digit 1 occurs 1 times:
1. In (2,1)
   The digit 1 is 11.11 % of the matrix/table


Please enter a digit from 0-9 to search the table for ("exit" to quit the program): exit
```