import os

def interpret_67(code):
    pointer = 0
    output = []

    i = 0
    while i < len(code):
        token = code[i]

        if token == "6":
            pointer += 1

        if token == "7":
            pointer -= 1

        if token == "77":
            john = output[-1]
            output.append(john)

        if token == "777":
            output.append(chr(pointer))
            pointer = 0
          
        if token == "7777":
            output.append(chr(pointer))

        i += 1

    print(''.join(output), '\n')

def run_file(path):
    with open(path, "r") as f:
        code = f.read()
        code = code.split()

        for i in range (len(code)):
            if not all(c in '67' for c in code[i]):
                code[i] = ''
            
            if "^" in code[i]:
                code[i] = ''
    
    interpret_67(code)

def run_all():
    for filename in os.listdir("."):
        if filename.endswith(".67"):
            print(f"Running {filename}...")
            run_file(filename)

if __name__ == "__main__":
    run_all()