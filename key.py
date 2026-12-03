import keyword
print(len(keyword.kwlist))

print('todays date',end=":")
print(2026,12,12,sep="/")

for i in range(1,20):
    print(i,end=' ')

import sys
print('hello python',file=sys.stdout)
print('error:',file=sys.stderr)    