def g(a,b):return a if b==0 else g(b,a%b)
print(g(84,30))
