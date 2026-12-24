import os
import subprocess
import importlib
import random
import math
import json

# set fixed seed for generating test cases
random.seed(123456789)

# locate evaldir
evaldir = os.path.join("..", "evaluation")
if not os.path.exists(evaldir):
    os.makedirs(evaldir)

# locate solutiondir
solutiondir = os.path.join("..", "solution")
if not os.path.exists(solutiondir):
    os.makedirs(solutiondir)

def write_json( data:dict ):
    """ A function to write JSON file"""
    with open(os.path.join("..", "evaluation", "tests.json"), "w", encoding="utf-8") as f:
        json.dump(data, f, indent = 2)

# generate test data
ntests = 20
cases = [ (3040, 0,1, 100), (3040,0,1,10000),(3040,0,1,1000000), (5331, 1,0,10000),(1774, 0,3,10000)]

while len( cases ) < ntests:
    seed = random.randint(1,10000)
    a = random.randint(0, 10)
    b = random.randint(a, 15)
    e = random.randint(2,6)
    n = 10**e
    if random.randint(0,1):
        case = (seed, a, b, n)
    else:
        case = (seed, b, a, n)

    if case not in cases:
        cases.append(case)
    
# generate unit tests for functions
exportdata = {"tabs": [] }
exportdata["tabs"].append( {"name": "Feedback",
                            "contexts": [] } )

i = -1

for test in cases:
    exportdata["tabs"][0]["contexts"].append({})
    i += 1    
    seed = test[0]
    a = test[1]
    b = test[2]
    n = test[3]
    
    # generate before expression
    beforecase = {"python": {"data": "import random; random.seed("+str(seed)+")"}}
    exportdata["tabs"][0]["contexts"][i]["before"] = beforecase
     
    exportdata["tabs"][0]["contexts"][i]["testcases"] = []
    
    # generate test expression        
    testcase = {"description": f"Uitvoeren met seed {seed} en invoer {a}, {b} en {n} leidt tot:",
                "input": {},
                "output": {} }
    
    # generate output to output file
    random.seed(seed)
    som = 0
    for _ in range(n):
        x = random.randint(min(a, b) * 100, max(a, b) * 100) / 100
        y = x / math.sqrt(1 + 2 * x)
        som += y

    integraal = (b - a) / n * som
    outputtxt = f"De bepaalde integraal van f van {a} tot {b} bedraagt {round(integraal, 6)}"
    
    # setup for return expressions
    testcase["input"]["stdin"] = [{"type": "integer", 
                                  "data": a },
                                  {"type": "integer", 
                                  "data": b },
                                  {"type": "integer", 
                                  "data": n }]
    testcase["output"]["stdout"] = {"type": "text", 
                                    "data": outputtxt }
    

    exportdata["tabs"][0]["contexts"][i]["testcases"].append( testcase )

write_json( exportdata )