import nn

x_train = [] #TODO
y_train = [] #TODO
x_test = [] #TODO
y_test = [] #TODO

epoch = 200
alpha = 0.1 #Learning Rate


#pred -> prediction
#gt -> ground truth
def loss(pred,gt):
    if len(pred) != len(gt):
        raise ValueError("Prediction and Ground truth must have same number of values")

    sum = 0
    for i in range(len(pred)):
        sum += ((pred[i]-gt[i])**2)
    return sum/len(pred)

model = nn.MLP(2,[4,4,1])



for i in range(epoch):

    prediction = [model(x) for x in x_train]
    error = loss(prediction,y_train)
    print(f"Current Error: {error}")

    error.backward()

    for param in model.parameters():
        param.data += -alpha * param.grad

        # #We're resetting the gradient of loss wrt each parameter for every loop
        param.grad = 0


