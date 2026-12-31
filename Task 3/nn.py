import random
from engine import Value

class Neuron:
    def __init__(self,count_inputs):
        self.weights = [Value(random.uniform(-1.0,1.0)) for i in range(count_inputs)]
        self.bias = Value(random.uniform(-1.0,1.0))

    def __call__(self,inputs):
        sum = Value(0) + self.bias
        for i in range(len(inputs)):
            sum += self.weights[i]*inputs[i]

        return sum.tanh()

class Layer:

    def  __init__(self,count_in,count_neurons):
        self.neurons = [Neuron(count_in) for i in range(count_neurons)]

    def __call__(self, inputs):
        output = [neuron(inputs) for neuron in self.neurons]
        return output


