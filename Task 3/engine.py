import math

class Value:

    def __init__(self,data,operation='',parents = (),grad = 0.0):
        #Initialise a Value node with no operation and no parent node
        self.data = float(data)
        self._parents = set(parents)
        self._operation = operation

        #Default backward function is set to None with a anonymous function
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

    def __pow__(self,other):

        #Verified the 'other' variable is either a integer or a float
        assert isinstance(other,(int,float))

        value = self.data**other
        output = Value(data=value,operation='exp',parents=(self,))

        def _backward():
            self.grad += output.grad * (other * (self.data**(other-1)))

        output._backward = _backward
        return output

    def __radd__(self, other):
        return self + other

    def __rmul__(self, other):
        return self * other

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return other + (-self)

    def __truediv__(self, other):
        return self * (other ** -1)

    def __rtruediv__(self, other):
        return other * (self ** -1)


    #tanh activation function
    def tanh(self):
        value = math.tanh(self.data)
        output = Value(data = value,operation="tanh",parents=(self,))

        def _backward():
            self.grad += output.grad * (1-(value**2))

        output._backward = _backward
        return output

    #Master backward propagation function from the very last node
    def backward(self):
        self.grad = 1.0
        parents = topo(self)
        for parent in parents:
            parent._backward()



#Topological Sorting algorithm
#AI Disclaimer! - Ai has been used for understanding and partially developing the topological sorting algorithm.
def topo(root: "Value"):
    assert isinstance(root,Value), "\'root\' must be a Value instance"
    explored = set()
    order = []

    def dfs(node: "Value"):
        if node not in explored:
            explored.add(node)
            for parent in node._parents:
                dfs(parent)
            order.append(node)
    
    dfs(root)
    order.reverse()
    return order

