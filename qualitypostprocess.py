# #!/usr/bin/env python3

# import csv
# from typing import Dict, List
# import numpy as np # type: ignore
# import matplotlib.pyplot as plt # type: ignore



# # Read results

def read_results(filename: str):
    results: Dict[int, int] = dict()
    with open(filename, 'r'):
        reader = csv.DictReader()
        for row in reader:
            number: int = reader["number"]
            result: int = reader["Leading zeros"]
            results[number] = result
    return results
        
    
    
    
def plotResults(data:dict[int,int],name: str, filename: str):
    keys = list(data.keys())
    values = list(data.values())
    plt.figure()
    
    


if __name__ == '__main__':
    raw_results: Dict[int, int] = \
        read_results("QualityTest.csv")
    plotResults(raw_results, "QualityTestHistogram", "QualityTest.csv")
    