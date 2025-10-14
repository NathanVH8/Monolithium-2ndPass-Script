import linecache
import re
from pathlib import Path
import subprocess

inputFile = input("Please enter filename of seeds list here: ")
preLineCount = len(open(inputFile, 'r', closefd=True).readlines())
lineCount = preLineCount-1
line = 1

folder = Path("output")
folder.mkdir(exist_ok=True)

for i in range(lineCount):
    fileLine = linecache.getline(inputFile, line, module_globals=None)
    interMed1 = re.search(pattern="seed\":[0-9]*,", string=fileLine, flags=0)
    interMed2 = interMed1.expand(template="\g<0>")
    seed = interMed2.strip('des":,')
    line = line+1
    command = '--seed %s > output\\%s.txt' % (seed,seed)
    interMedFile1 = '%s.txt' % seed
    interMedFile2 = 'output/%s' % interMedFile1
    fileName = open(file=interMedFile2, mode='x', closefd=True)
    subprocess.run(args=["uv", "run", "rustlith", "find", "--step", "1024", "--seed", seed], text=True, stdout=fileName)