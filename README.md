# 67 interpreter

## This is a very simple program that inteprets the 67 programming language

### how to use
1. download the program
2. open a file in the folder with the .67 file extension
3. run 
    ```bash
    python3 main.py
    ``` 
    in the terminal to run the .67 file

note: 
- the .67 files are automatically detected and runned
- the .67 files are ran in alphabetical order
- hello.67 is a test file for testing that prints ```HELLO WORLD```



## grammar rules for 67:
1. A program consists of 1 line of code, with pointer to the exact location of what to execute
2. The line of code can only contain the characters '6' and '7'
3. The line of code is split by spaces into tokens
4. The program ends when it reaches the end of the line
5. The program ignores any characters that are not '6' or '7'
6. The program ignores any tokens that are not '6', '7', '77', '777', or '7777'
7. Comments in the .67 files can be writen with ```^``` at the start and a space at the end to denote end of comment

## pointer rules for 67:
1. The pointer starts at the the first character in ASCII table
2. The pointer moves right when it encounters a '6'
3. The pointer moves left when it encounters a '7'
4. The pointer prints the previous character when it encounters a '77' and continues from the current position
5. The pointer prints the current character when it encounters a '777' and resets pointer to 0
6. The pointer prints the current character when it encounters a '7777' and continues from the current position

## Note
- this program is created solely to amuse others