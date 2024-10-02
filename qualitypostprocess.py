# #!/usr/bin/env python3

# import csv
# from typing import Dict, List
# import numpy as np # type: ignore
# import matplotlib.pyplot as plt # type: ignore



# # Read results

# def read_numbers(filename: str) -> List[int]:
#     numbers = []
#     with open(filename,'r') as f:
#         reader = csv.reader(f)
#         for row in reader:
#             if 'Leading zeros' in row[0]:
#                 continue
#             try:
#                 num = int([0])
#                 if 1 <= num <= 32:
#                     numbers.append(num)
#             except ValueError:
#                 continue
#     return numbers


                
            



# def plot_hashedQualityDistribution(res: Dict[str,np.ndarray], 
#     filename: str):
#     (fig, ax) = plt.subplots()
#     algorithms = ['cubic', 'quadratic', 'hashmap']
#     for algorithm in algorithms:
#         ns = res[algorithm][:,0]
#         means = res[algorithm][:,1]
#         stds = res[algorithm][:,2]
#         ax.errorbar(ns, means, stds, marker='o', 
#             capsize = 3.0)
#     ax.set_xlabel('Number of elements $n$')
#     ax.set_ylabel('Time (s)')
#     ax.set_xscale('log')
#     ax.set_yscale('log')
#     ax.legend(['Cubic algorithm', 
#         'Quadratic algorithm', 'Hashmap algorithm', 
#         ])
#     fig.savefig(filename)




# if __name__ == '__main__':
    
#     listFromcsv: = read_numbers('QualityTest.csv')
    
#     raw_results: Dict[str,Dict[int,List[float]]] = \
#         read_numbers('QualityTest.csv')
#     refined_resultsQualityTest: Dict[str,np.ndarray] = dict()
    
    
#     plot_hashedQualityDistribution(refined_resultsQualityTest,"Hashed values")
    
    