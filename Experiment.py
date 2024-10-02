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


# how many different values of n
I_MAX: int = 30
# the different values of n
NS: List[int] = [int(30 * 1.41**i) \
    for i in range(I_MAX)]
# how many repetitions for the same n
M: int = 5
# seed for the pseudorandom number generator
SEED: int = 314159
# the PRNG object
rng = np.random.default_rng(SEED)
# The generated input:
# The dictionary maps n to a list of lists
# each list contains M lists of n ints
INPUT_DATA: Dict[int,List[List[int]]] = {
    n : [rng.integers(1, 2**28, n) \
         for _ in range(M)] \
    for n in NS
}

def benchmark(algorithm: str, method: str)-> \
    List[Tuple[int,float]]:
    results: List[Tuple[int,float]]
    
    for n in NS:
        result_n: List[Tuple[int,float]] = list()
        for i in range(M):
            input: list[int] = INPUT_DATA[i][n]
            result_n.append((n,algorithm(n,input)))
            results += result_n
    return results
   
    

# def distinctElements(n: int, elements: List[int])-> float:
#     mySet = set()
#     for x in range(0,n):
#         mySet.add(elements[x])
#     return len(mySet)

if __name__ == '__main__':
    with open('SetMethodResults.csv','w') as f:
        writer = csv.DictWriter(f,fieldnames=["setMethod", "n","time"])
        writer.writeheader()
    results: List[Tuple[int,float]]=\
        benchmark("SetMethod", "jar")
    for n,t in results:
        writer.writerow({
            "algorithm": "SetMethod",
            "n": n,
            "time" : t
        })
        
# For i=0; i<10^6 i++
# do Hash(i+1);
# make plot with that, with 
# 32 different outcomes. 
# How many outcomes did we have with 32 zero's
# How many outcomes did we have with 31 zero's
# How many outcomes did we have with 30 zero's
# etc etc etc


            
    
    