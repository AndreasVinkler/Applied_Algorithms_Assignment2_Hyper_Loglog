#!/usr/bin/env python3

import csv
from typing import Dict, List
import numpy as np # type: ignore
import matplotlib.pyplot as plt # type: ignore



# Read results

def read_results(filename: str)-> \
    Dict[str,Dict[int,List[float]]]:
    results: Dict[str,Dict[int,List[float]]] = dict()
    with open(filename,'r') as f:
        reader = csv.DictReader(f)
        for row in reader:
            algorithm: str = row['algorithm']
            n: int = int(row['n'])
            t: float = float(row['time'])
            if algorithm not in results:
                results[algorithm] = dict()
            if n not in results[algorithm]:
                results[algorithm][n] = list()
            results[algorithm][n].append(t)
    return results



if __name__ == '__main__':
    raw_results: Dict[str,Dict[int,List[float]]] = \
        read_results('resultsThreeSum_60s.csv')
    