import random
from engine import Value

class Neuron:
    def __init__(self,count):
        self.weights = [Value(random.uniform(-1.0,1.0)) for i in range(count)]
        self.bias = Value(random.uniform(-1.0,1.0))

    def __call__(self,inputs):
        sum = Value(0) + self.bias
        for i in range(len(inputs)):
            sum += self.weights[i]*inputs[i]

        return sum.tanh()

