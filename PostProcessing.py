#!/usr/bin/env python3
import csv
from typing import Dict, List, Tuple
import numpy as np

def read_results(filename: str)-> \
    Dict[str,Dict[int,List[float]]]:
    results: Dict[str,Dict[int,List[float]]] = dict()
    with open(filename,'r') as f:
        reader = csv.DictReader(f)
        for row in reader:
            algorithm: str = row['method']
            n: int = int(row['n'])
            t: float = float(row['Number Of Distinct Elements'])
            if algorithm not in results:
                results[algorithm] = dict()
            if n not in results[algorithm]:
                results[algorithm][n] = list()
            results[algorithm][n].append(t)
    return results


# def plotAlgorithms(name: str, results: dict[int, list[float]]):
    






# if __name__ == '__main__':
#     raw_results: Dict[str,Dict[int,List[float]]] = \
#         read_results('Results.csv')
#     for str, dict in raw_results.items():
#         plotAlgorithms(str, dict)
    