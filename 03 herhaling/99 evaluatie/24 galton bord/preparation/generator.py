import os
import random
import json

# set fixed seed for generating test cases
random.seed(123456789)

# locate evaldir
evaldir = os.path.join("..", "evaluation")
if not os.path.exists(evaldir):
    os.makedirs(evaldir)

def write_json( data:dict ):
    """ A function to write JSON file"""
    with open(os.path.join("..", "evaluation", "tests.json"), "w", encoding="utf-8") as f:
        json.dump(data, f, indent = 2)

# generate test data
ntests = 20
cases = [(10,),(15,)]
while len( cases ) < ntests:
    e = random.randint(0,5)
    n = random.randint(10**e, 10**(e+1))
    
    case = (n,)
    if case not in cases:
        cases.append(case)

cases.sort()


seeds = [ ]
while len( seeds ) < ntests:
    seed = random.randint(1,10000)
    seeds.append( (seed,) )
    
# generate unit tests for functions
exportdata = {"tabs": [] }
exportdata["tabs"].append( {"name": "Feedback",
                            "contexts": [] } )

i = -1

for test in cases:
    exportdata["tabs"][0]["contexts"].append({})
    i += 1
        
    seed = seeds[i][0]
    # generate before expression
    beforecase = {"python": {"data": "import random; random.seed("+str(seed)+")"}}
    exportdata["tabs"][0]["contexts"][i]["before"] = beforecase
    
    exportdata["tabs"][0]["contexts"][i]["testcases"] = []
       
    # PROGRAM IMPLEMENTATION
    random.seed(seed) #setting the seed
    n = test[0]
    
    pos = 0
    for _ in range(n):
        if random.randint(0, 1) == 0:
            pos -= 1
        else:
            pos += 1
            
    plaats = pos // 2 + (n // 2)

    inputtxt = n
    outputtxt = f"De bal komt terecht in vak {plaats}\n"
    
    
    # generate test expression
    testcase = {"description": f"Uitvoeren met seed {seed} leidt tot het onderstaande (met als invoer {inputtxt})",
                "input": {},
                "output": {} }

    # fill in the testcase
    testcase["input"]["stdin"] = {"type": "text", 
                                  "data": inputtxt }
    testcase["output"]["stdout"] = {"type": "text", 
                                    "data": outputtxt }
    

    exportdata["tabs"][0]["contexts"][i]["testcases"].append( testcase )

write_json( exportdata )