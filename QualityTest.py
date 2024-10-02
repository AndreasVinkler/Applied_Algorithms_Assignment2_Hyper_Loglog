import csv
import subprocess
# from typing import List


def run_java(jar: str, arg: str, input: str)->str:
    p = subprocess.Popen(['java','-jar',arg], 
        stdin=subprocess.PIPE, 
        stdout=subprocess.PIPE)
    (output,_) = p.communicate(input.encode('utf-8'))
    return output.decode('utf-8')

def benchMark()-> list[int]:
    ResultList = []
    for n in listOfNumbers:
        n = format(n, '08x')
        n = '0x'+n
        print(n)
        result: str = run_java("hyperloglogmethod/app/build/libs/app.jar","HyperLogLog",n)
        print(result)
        result = int(result, 16)
        ResultList.append(result)
    return ResultList    

listOfNumbers = []
for number in range(0,10**6):
    listOfNumbers.append(number)

if __name__ == '__main__':
    with open("QualityTest.csv","w") as f:
        writer = csv.DictWriter(f,fieldnames=["Leading zeros"])
        writer.writeheader()
        QualityResults = benchMark()
        for result in QualityResults:
            writer.writerow(
                {
                    "Leading zeros": result
                }
            )
        