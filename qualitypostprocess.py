# #!/usr/bin/env python3

import csv
from typing import Dict, List
import numpy as np # type: ignore
import matplotlib.pyplot as plt # type: ignore



# # Read results

def read_results(filename: str) -> Dict[str, np.ndarray]:
    results: Dict[str, np.ndarray] = {}
    
    with open(filename, 'r') as csvfile:
        reader = csv.DictReader(csvfile)
        numbers = []
        leading_zeros = []
        
        for row in reader:
            number: int = int(row["number"])
            zeros: int = int(row["Leading zeros"])
            numbers.append(number)
            leading_zeros.append(zeros)

        # Store the data as numpy arrays
        results["data"] = np.array(list(zip(numbers, leading_zeros)))
    
    return results
        
    
    
    
def plot_results(data: Dict[str, np.ndarray], filename: str):
    (fig, ax) = plt.subplots()

    # Extract the values from the numpy array
    ns = data["data"][:, 0]  # numbers
    values = data["data"][:, 1]  # leading zeros
    
    # Optional: Define some mock standard deviations for the error bars
    stds = np.sqrt(values)  # Example error (just for visual purposes)
    
    ax.bar(ns, values, color='skyblue')

    ax.set_xlabel('Number')
    ax.set_ylabel('Leading Zeros')
    ax.set_title('Leading Zeros Distribution')
    
    ax.set_xscale('linear')  # You can use 'log' if you want a logarithmic scale
    ax.set_yscale('log')  # Adjust the scale as necessary

    ax.set_title('Leading Zeros Distribution')

    fig.savefig(filename)
    # plt.show()
    


if __name__ == '__main__':
    raw_results = read_results("QualityTest.csv")
    plot_results(raw_results, "QualityTestHistogram.png")