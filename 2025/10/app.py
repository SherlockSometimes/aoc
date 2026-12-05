import re
from heapq import heappop, heappush

class Machine:
    def __init__(self,str_):
        self.indicator = re.findall(r'\[(.*?)\]', str_)[0]
        self.buttons = [int(x) for x in re.findall(r'\((.*?)\)', str_)]
        self.joltage = re.findall(r'\{(.*?)\}', str_)[0]

def process(input_):
    '''
    Process the input data
    
    :param input_: File input data
    '''
    machines = []
    for line in input_:
        machines.append(Machine(line))

    heap = []
    for machine in machines:
        for btn in machine.buttons:
            heappush(heap, (1, btn, btn))

        while True:
            (presses, button, lights) = heappop(heap)

            if lights == machine.indicator:
                return presses

            for btn in machine.buttons:
                heappush(heap, (presses + 1, btn, lights ^ btn))
    print("done")

# def part_1():
#     return max_area

# def part_2():
#     return max_area

with open('2025/10/test.txt') as f:
    process(f.readlines())
    # print("Total: %s" %(part_1 ()))
    # print("Total 2: %s" %(part_2 ()))