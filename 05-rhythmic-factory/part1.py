#!/usr/bin/env python3

input = "[9] [*9] [/2] [1->9] [oct] [bksp]"

def parseButton(button: str) -> tuple[str, int | None, int | None]:
    button = button.strip("[]")
    cmd = ''.join([i for i in button if not i.isdigit()])
    
    if cmd == "->":
        A = button.split("->")[0]
        B = button.split("->")[1]
        return cmd, int(A), int(B)
    else:
        val = ''.join([i for i in button if i.isdigit()])
        if val == '':
            val = None
        else:
            val = int(val)

        if cmd == "":
            cmd = "input"
        
    return cmd, val, None

def executeButton(button: str, counter: int | None) -> int:
    cmd, A, B = parseButton(button)
    
    if counter is None:
        counter = 0
    
    if cmd == "oct":
        counter = int(oct(counter)[2:])
    elif cmd == "bksp":
        if len(str(counter)) > 1:
            counter = int(str(counter)[:-1])
        else:
            counter = 0
    else:
        if A is not None:
            if cmd == "input":
                if counter >=0:
                    counter = int(f"{counter}{A}")
                else:
                    counter = A   
            elif cmd == "*":
                counter *= A
            elif cmd == "/":
                counter //= A
            elif cmd == "->":
                counter = int(str(counter).replace(str(A), str(B)))
    return counter

def main():
    
    sequences = [f"{a}" for a in input.split(" ")]
    sequences.extend([f"{a} {b}" for a in input.split(" ") for b in input.split(" ")])
    sequences.extend([f"{a} {b} {c}" for a in input.split(" ") for b in input.split(" ") for c in input.split(" ")])
    
    results: set[int] = set()
    
    for sequence in sequences:
        counter = 0
        for button in sequence.split(" "):
            counter = executeButton(button, counter)
        results.add(counter)
    
    print(f"Sum of all distinct values: {sum(results)}")
        
main()