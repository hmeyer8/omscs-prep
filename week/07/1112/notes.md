# FP ch 2

### Genexps (Generator expression)

for initializing tuples, arrays and other types of sequences we could start from a listcomp, but a genexp saves memory because it yields items one by one using the iterator protocol instead of building a whole list just to feed another constructor

genexps ust the same syntax as listcomps but are enclosed in parenthesis instead of brackets. 

Below we will initialize a tuple and array from a genexp

```py
symbols = '$¢£¥€¤'
x = tuple(ord(symbol) for symbol in symbols)
print("tuple genexp:\n", x)
import array
y = array.array('I', (ord(symbol) for symbol in symbols))
print("array genexp:\n", y)
```

Below we will use a cartesian product to print out a roster of T shirts of two colors in three sizes. 

```py

colors = ['black', 'white']
sizes = ['S', 'M', 'L']

for tshirts in ('%s %s' % (c,s) for c in colors for s in sizes):
    print(tshirts)
```
here instead of the other example with the listcomp the six item list of tshirts are never built into memory: the genexp feeds the for loop producing one at a time. 


### Tuples are not just immutable lists

Can be used as an immutable list and also as records with no field names

#### Tuples as records

