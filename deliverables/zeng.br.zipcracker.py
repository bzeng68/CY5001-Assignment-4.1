#!/usr/bin/python3

import zipfile # Library to extract zip files
import time # Library to measure the time spent in the cracking process
import sys # Library to access the arguments of the script

zfile = sys.argv[1] 
dfile = sys.argv[2]
filezip = zipfile.ZipFile(zfile) # We used the "zipfile" library to open the zipped file.
passFile = open(dfile) # opening the dictionary file.

def calc_stats(start, count):
    end = time.perf_counter()
    time_elapsed = end - start
    print(f"Time consumed: {round(time_elapsed, 16)} seconds")
    print(f"Passwords attempted: {count}. At {round(count / time_elapsed, 16)} tries per second")

count = 0
start = time.perf_counter()
for line in passFile.readlines():
    password = line.strip("\n") # removing the end of line
    codedpass = bytes(password, 'utf-8') # password encoded in binary
    count += 1
   
    # trying the password using "zipfile" library
    try:
        filezip.extractall(pwd=codedpass)
    except: # if the password was not successful, then print it
        # print (" ** Attempted ** " + password)
        # Removing the output operation drastically improves our crack speed (reduces by about 26.52%)
        pass
    else:
        print ("[------- Password Found ---------] --> " + password)
        calc_stats(start, count)
        exit(0)

        
print ("[-] Password not found")
calc_stats(start, count)
exit(1)