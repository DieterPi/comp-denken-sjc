import os
import importlib.util
import random
import ruamel.yaml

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
ntests = 30
cases = [[1, 2, 3],[5, 9, 9],[9], [9, 9, 9, 9], [1,9],[2, 9, 0, 9, 9], [3, 2, 9, 9, 9, 9]]
while len(cases) < ntests:
    e = random.randint(0,10)
    getal = random.randint(10**e,10**(e+1))
    case = [int(i) for i in str(getal)]
    if case not in cases:
        cases.append(case)
    
    
cases = sorted(cases, key = lambda x : int(''.join([str(n) for n in x])))


# generate unit tests for functions
yamldata = []

# Generate first tab
tabtitle = "Feedback"

yamldata.append( {'tab': tabtitle, 'contexts': []})

for i in range(len(cases)):
    case = cases[i]

    yamldata[0]['contexts'].append( {'testcases' : []})
    
    # setup for return expressions
    expression_name = f"plus_een({case})"
    result = module.plus_een(case)

    # setup for return expressions
    testcase = { "expression": expression_name, "return": result }
    yamldata[0]['contexts'][i]["testcases"].append( testcase)


write_yaml(yamldata)