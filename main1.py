'''
import sys
print('hello python',file=sys.stdout)
print('error:',file=sys.stderr)  
'''
import sys
print('Name:Muzammil,Class:41A,Age:18',file=sys.stdout)
print('BSC AI',file=sys.stderr)

import time
for i in range(1,10):
    print(i,end='\r',flush=False)
    time.sleep(1)