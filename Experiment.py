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
    -> set[int]:
    rng = np.random.default_rng(randomSeed)
    setOfRandomIntegers = set()
    while len(setOfRandomIntegers) < length:
        setOfRandomIntegers.add(rng.integers(1, 2**28))
    return setOfRandomIntegers
    
    
def benchmark(input: dict[int, list[int]], algorithm, jar)->dict[int, float]:
    results = {}
    for n,integers in input.items():
        input_string: str = f'{len(integers)}\n' + \
            ' '.join(map(str,integers))
        result: float = run_java(jar, algorithm, input_string)
        results[n] = result
    return results

INSTANCES: List[Tuple[str,str]] = [
    ('HyperLogLog512', 'hyperloglogmethod/app/build/libs/app.jar'),
    ('HyperLogLog1024', 'hyperloglogmethod/app/build/libs/app.jar'),
    ('HyperLogLog2048', 'hyperloglogmethod/app/build/libs/app.jar')
]


if __name__ == '__main__':
    
    dictOfInputs = {}
    number = 128 #this is the smallest input
    randomSeed = 68473
    while number < 10**6:
        dictOfInputs[number] = createRandomInput(randomSeed, number)
        number = number*1.25
        number = int(number)
        
        
    with open('Results.csv','w') as f:
        writer = csv.DictWriter(f,fieldnames=["method", "m", "n","Number Of Distinct Elements"])
        writer.writeheader()
        for algorithm, jar in INSTANCES:
            m_value = int(''.join(filter(str.isdigit, algorithm)))
            resultDict = benchmark(dictOfInputs, algorithm, jar)
            for n,elements in resultDict.items():
                    writer.writerow({ 
                        'method' : algorithm,
                        'm': m_value,
                        'n' : n,
                        'Number Of Distinct Elements' : elements.strip()
                    })
        

        
        
# For i=0; i<10^6 i++
# do Hash(i+1);
# make plot with that, with 
# 32 different outcomes. 
# How many outcomes did we have with 32 zero's
# How many outcomes did we have with 31 zero's
# How many outcomes did we have with 30 zero's
# etc etc etc


            
    
    