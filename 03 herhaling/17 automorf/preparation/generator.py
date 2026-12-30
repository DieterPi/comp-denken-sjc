import os
import sys
import importlib.util
import random
import ruamel.yaml
import subprocess
import math

yaml = ruamel.yaml.YAML()

# set fixed seed for generating test cases
random.seed(12345678)

# locate evaldir
evaldir = os.path.join('..', 'evaluation')
if not os.path.exists(evaldir):
    os.makedirs(evaldir)

# locate solutiondir
solutiondir = os.path.join('..', 'solution')
if not os.path.exists(solutiondir):
    os.makedirs(solutiondir)

def write_yaml( data:list ):
    """ A function to write YAML file"""
    with open(os.path.join('..', 'evaluation', 'tests.yaml'), 'w', encoding='utf-8') as f:
        yaml.dump(data, f)


module_name = 'solution'
file_path = os.path.join(solutiondir, 'solution.nl.py')
spec = importlib.util.spec_from_file_location(module_name, file_path)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

def is_automorf(getal):
    kwadraat = getal ** 2
    automorf = True
    while getal > 0:
        getal_cijfer = getal % 10
        getal //= 10
        
        kwadraat_cijfer = kwadraat % 10
        kwadraat //= 10
        if kwadraat_cijfer != getal_cijfer:
            automorf = False
    return automorf

# generate test data
ntests= 30
cases = [(25,), (376,), (11,), (5,), (6,),(8,),(625,),(9376,),(90625,)]
while len(cases) < ntests:
    e = random.randint(0,6)
    getal = random.randint(10**e,10**(e+1))
    
    if random.randint(0,1):
        while not is_automorf(getal):
            getal = random.randint(10**e,10**(e+1))
    else:
        while is_automorf(getal):
            getal = random.randint(10**e,10**(e+1))

    case = (getal,)
    if case not in cases:
        cases.append(case)
    
cases.sort()

# generate unit tests for functions
yamldata = []

# input, expression, statement or stdin?
input = 'stdin'
# output, stdout or return?
output = 'stdout'
tabtitle = "Feedback"

yamldata.append( {'tab': tabtitle, 'contexts': []})

for i in range(len(cases)):
    test = cases[i]
    yamldata[0]['contexts'].append( {'testcases' : []})
    # generate test expression
    # add input to input file
    stdin = '\n'.join(f'{line}' for line in test)

    # generate output to output file
    script = os.path.join(solutiondir, 'solution.nl.py')
    process= subprocess.run(
        ['python3', script],
        input=stdin,
        encoding='utf-8',
        capture_output=True
    )
    
    result_lines = process.stdout.split("\n")
    result_lines = [x for x in result_lines[:-1]] ## drop last element
    
    outputtxt = ""
    for line in result_lines:
        if not(line.startswith( 'Geef' ) or line.startswith( 'Voer' )):
            print(line)
            outputtxt += line + "\n"
            
    testcase = { input: stdin, output: outputtxt }            
    yamldata[0]['contexts'][i]["testcases"].append( testcase)


write_yaml(yamldata)

