import csv
from typing import Dict, List, Tuple
import numpy as np # type: ignore
import subprocess


def run_java(jar: str, arg: str, input: str)->str:
    p = subprocess.Popen(['java','-jar',jar,arg], 
        stdin=subprocess.PIPE, 
        stdout=subprocess.PIPE)
    (output,_) = p.communicate(input.encode('utf-8'))
    return output.decode('utf-8')

def createRandomInput(randomSeed: int, length: int)\
    -> list[int]:
    rng = np.random.default_rng(randomSeed)
    listOfRandomIntegers = []
    length = int(length)
    listOfRandomIntegers.append(rng.integers(1, 2**28, length))
    return listOfRandomIntegers
    
def benchmark(input: dict[int, list[int]], algorithm, jar)->dict[int, float]:
    results = {}
    for n,list in input.keys():
        input_string: str = f'{len(list)}\n' + \
            ' '.join(map(str,list))
        result: float = run_java(jar, algorithm, input_string)
        results[n] = result
    return results

INSTANCES: List[Tuple[str,str]] = [
    ('HyperLogLog', 'hyperloglogmethod/app/build/libs/app.jar'),
    ('HashSet', 'hashsetmethod/app/build/libs/app.jar')
]


if __name__ == '__main__':
    with open('SetMethodResults.csv','w') as f:
        writer = csv.DictWriter(f,fieldnames=["method", "n","Number Of Distinct Elements"])
        writer.writeheader()
    dictOfInputs = {}
    number = 128 #this is the smallest input
    randomSeed = 1500
    while number < 10**6:
        dictOfInputs[number] = createRandomInput(randomSeed, number)
        number = number*1.5
    for algorithm, jar in INSTANCES:
        resultDict = benchmark(dictOfInputs, algorithm, jar)
        for (n,elements) in resultDict:
                writer.writerow({ 
                    'algorithm' : algorithm,
                    'n' : n,
                    'Number Of Distinct Elements' : elements
                })
        

        
        
# For i=0; i<10^6 i++
# do Hash(i+1);
# make plot with that, with 
# 32 different outcomes. 
# How many outcomes did we have with 32 zero's
# How many outcomes did we have with 31 zero's
# How many outcomes did we have with 30 zero's
# etc etc etc


            
    
    