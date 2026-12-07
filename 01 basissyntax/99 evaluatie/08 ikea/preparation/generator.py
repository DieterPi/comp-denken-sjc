import os
import sys
import importlib.util
import random
import ruamel.yaml
import subprocess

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

# generate test data
ntests= 20
cases = [("BORKHOLM", "802.758.87", "A", 14),
         ("SKOGLIDEN", "491.305.62", "K", 7),
         ("FJÄLLBO", "203.611.45", "C", 22),
         ("TROSSEN", "004.218.36", "F", 3),
         ("LINDBACKA", "695.042.18", "B", 31),
         ("KVARNSTEN", "350.877.09", "M", 18),
         ("ÖSTERVIK", "127.390.54", "D", 9),
         ("GRÖNHAGA", "780.156.23", "H", 26),
         ("SANDSKÄR", "062.904.71", "E", 12),
         ("BJÖRKNÄS", "418.533.80", "L", 5),
         ("HAVSBRIS", "907.214.66", "G", 37),
         ("MOSSLUND", "305.012.09", "J", 1),
         ("STENVIKEN", "561.788.42", "N", 20),
         ("TALLDUNGE", "849.067.15", "P", 11),
         ("ÄNGSLYCKA", "036.495.27", "R", 29),
         ("VINTERGÅRD", "274.820.93", "S", 8),
         ("BRYGGHUS", "612.349.04", "T", 16),
         ("NORRHOLM", "958.103.38", "V", 24),
         ("KLIPPAN", "180.672.51", "W", 2),
         ("SJÖBODA", "523.986.70", "Z", 33)]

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
