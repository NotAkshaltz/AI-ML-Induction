import torch
import engine
import random

a = random.random()
b = random.random()

a_torch = torch.tensor([a],dtype=torch.float64,requires_grad=True)
a_engine = engine.Value(a)

b_torch = torch.tensor([b],dtype=torch.float64,requires_grad=True)
b_engine = engine.Value(b)


output_torch = (a_torch*b_torch+a_torch).tanh()
output_engine = (a_engine*b_engine+a_engine).tanh()

output_torch.backward()
output_engine.backward()

a_diff = abs(a_torch.grad.item() - a_engine.grad)
b_diff = abs(b_torch.grad.item() - b_engine.grad)

if a_diff < 0.0001 and b_diff < 0.0001:
    print("Test Passed!")


