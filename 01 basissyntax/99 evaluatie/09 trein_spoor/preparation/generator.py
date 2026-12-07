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
cases = [("IC", 2512, "14", "27", 5),
         ("L", 3961, "13", "05", 12),
         ("IC", 1838, "17", "42", 3),
         ("P", 7015, "16", "58", 8),
         ("S", 1971, "17", "03", 2),
         ("IC", 2134, "19", "16", 11),
         ("L", 4527, "15", "50", 1),
         ("IC", 3405, "12", "00", 6),
         ("P", 8241, "16", "34", 14),
         ("S", 2068, "10", "47", 4),
         ("L", 1182, "21", "09", 7),
         ("IC", 4410, "18", "25", 9),
         ("IC", 2903, "10", "08", 15),
         ("L", 6612, "23", "01", 2),
         ("P", 7348, "17", "07", 10),
         ("S", 3317, "13", "38", 22),
         ("IC", 1607, "11", "30", 13),
         ("L", 5094, "19", "59", 3),
         ("IC", 3721, "11", "14", 18),
         ("P", 8506, "18", "52", 6)]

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
