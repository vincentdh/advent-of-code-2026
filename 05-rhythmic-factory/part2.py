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

def executeButton(button: str, counter: int | None) -> int | None:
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
                
    if counter > 9999:
        return None
        
    return counter

def main():
    buttons = input.split(" ")
    
    values: set[int] = set()
    queue: set[int] = set()
    
    values.add(0)
    queue.add(0)
    
    while len(queue) > 0:
        counter = queue.pop()
        for button in buttons:
            newCounter = executeButton(button, counter)
            if newCounter is not None and newCounter not in values:
                values.add(newCounter)
                queue.add(newCounter)
    
    print(f"Sum of all distinct ({len(values)}) values: {sum(values)}")
main()