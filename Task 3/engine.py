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
        output = Value(data=product,operation='*',parents=parents)

        #Setting the gradient of the two parent nodes (self,other) using chain rule
        def _backward():
            self.grad += output.grad * other.data
            other.grad += output.grad * self.data

        #We don't run the _backward function yet
        #We call it from the 'master' backward function
        output._backward = _backward
        return output


    def __add__(self, other):
        #Covers cases where the other number added with the Value instance is a constant number
        if not isinstance(other, Value):
            other = Value(other)

        total = self.data + other.data
        parents = (self,other)
        output = Value(total,operation="+",parents=parents)


        # Internal backward propagation function.
        # Gradient of the parent nodes(ie. self and other) will have the same value as the output gradient as
        # addition only offsets the function and does not scale up or down like multiplication and division     
        def _backward():
            self.grad += 1.0*output.grad
            other.grad += 1.0*output.grad

        #We don't run the _backward function yet
        #We call it from the 'master' backward function
        output._backward = _backward
        return output

    def __neg__(self):
        #Uses the same backward propagation engine from the __mul__ method
        return self * -1



