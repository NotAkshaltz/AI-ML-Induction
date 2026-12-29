class Value:

    def __init__(self,data,operation='',parents = (),grad = 0.0):
        #Initialise a Value node with no operation and no parent node
        self.data = float(data)
        self._parents = set(parents)
        self._operation = operation
        self._backward = lambda: None
        self.grad = grad

    def __repr__(self):
        return f"(Value: {self.data} | Operation: {self._operation})"

    def __mul__(self, other):

        #Covers cases where the other number multiplied with the Value instance is a constant number
        if not isinstance(other, Value):
            other = Value(other)

        #self,other are instances of the Value Class
        product = self.data * other.data
        parents = (self,other)
        return Value(data=product,operation='*',parents=parents)

    def __add__(self, other):
        #Covers cases where the other number added with the Value instance is a constant number
        if not isinstance(other, Value):
            other = Value(other)

        total = self.data + other.data
        parents = (self,other)
        return Value(data=total,operation="+",parents=parents)

    def __neg__(self):
        #Uses the same backward propagation engine from the __mul__ method
        return self * -1



