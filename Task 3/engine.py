class Value:

    def __init__(self,data,operation='',parents = ()):
        '''Initialise a Value node with no operation and no parent node'''
        self.data = float(data)
        self._parents = set(parents)
        self._operation = operation
        self._backward = lambda: None

    def __repr__(self):
        return f"(Value: {self.data} | Operation: {self._operation})"

    def __mul__(self, other):
        #self,other are instances of the Value Class
        product = self.data * other.data
        parents = (self,other)
        return Value(data=product,operation='*',parents=parents)

    def __add__(self, other):
        sum = self.data + other.data
        parents = (self,other)
        return Value(data=sum,operation="+",parents=parents)



