# symbols = '$¢£¥€¤'
# x = tuple(ord(symbol) for symbol in symbols)
# print("tuple genexp:\n", x)
# import array
# y = array.array('I', (ord(symbol) for symbol in symbols))
# print("array genexp:\n", y)

colors = ['black', 'white']
sizes = ['S', 'M', 'L']

for tshirts in ('%s %s' % (c,s) for c in colors for s in sizes):
    print(tshirts)