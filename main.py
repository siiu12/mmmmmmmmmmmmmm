import io
import tokenize
code= 'x=10'
step1= io.StringIO(code).readline
step2= tokenize.generate_tokens(step1)
print(step2)
lst=[]
for i in step2:
    if i.string():
        lst.append(i.string)
print(lst)        
import ast
code ="x=10"
ste1=ast.parse(code)
print(ast.dump(step1))