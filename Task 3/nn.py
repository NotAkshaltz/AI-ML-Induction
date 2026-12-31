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

    def parameters(self):
        return self.weights + [self.bias]

class Layer:

    def  __init__(self,count_in,count_neurons):
        self.neurons = [Neuron(count_in) for i in range(count_neurons)]

    def __call__(self, inputs):
        output = [neuron(inputs) for neuron in self.neurons]
        return output

    def parameters(self):
        parameters = []

        for neuron in self.neurons:
            parameters.extend(neuron.parameters())

        return parameters

class MLP:

    def __init__(self,input_count,layer_sizes: list[int]):

        #Stores Layer objects
        self.layers = []

        for i in range(len(layer_sizes)):
            self.layers.append(Layer(input_count,layer_sizes[i]))
            input_count = layer_sizes[i]


    def __call__(self,inputs):
        '''Runs a forward pass through all the layers , feeding each layer's output into the input of the next layer'''

        output = []

        for layer in self.layers:
            output = layer(inputs)
            inputs = output

        
        if len(output) == 1:
            return output[0]
        return output

    def parameters(self):
        parameters = []

        for layer in self.layers:
            parameters.extend(layer.parameters())

        return parameters

