import nn
import csv
import random
import matplotlib.pyplot as plt
import statistics

#Change the shuffling order to see varying results
random.seed(100)

file = open("penguins.csv","r",newline="")
reader = csv.DictReader(file)
features = ["bill_length_mm", "bill_depth_mm", "flipper_length_mm", "body_mass_g"]
split_ratio = 0.8 #Ratio of data used for training

data = []
for row in reader:
    if row["species"] == "Adelie":
        label = 1.0

    elif row["species"] == "Chinstrap":
        label = -1.0

    #for skipping any species except Adelie and Chinstrap
    else:
        continue

    #skips empty values if any
    try:
        x=[
            float(row["bill_length_mm"]),
            float(row["bill_depth_mm"]),
            float(row["flipper_length_mm"]),
            float(row["body_mass_g"]),
        ]
        data.append((x, label))

    except ValueError:
        continue
file.close()


random.shuffle(data)
count = round(len(data)*split_ratio)
x_train = [row[0] for row in data[:count]]
x_test = [row[0] for row in data[count:]]
y_train = [row[1] for row in data[:count]]
y_test = [row[1] for row in data[count:]]


#Standardising the data so that the activation function doesn't get saturated
for column in range(len(features)):
    values = [row[column] for row in x_train]
    mean = statistics.mean(values)
    std = statistics.stdev(values)

    #Updating the x_train and x_test with the normalised data
    for row in x_train:
        row[column] = (row[column]-mean)/std
    for row in x_test:
        row[column] = (row[column]-mean)/std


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


#initialises model with number of features and number of hidden layers and number of outputs
model = nn.MLP(len(features),[4,4,1])



losses = []
for i in range(epoch):

    prediction = [model(x) for x in x_train]
    error = loss(prediction,y_train)
    print(f"Current Error: {error}")
    losses.append(error.data)

    error.backward()

    for param in model.parameters():
        param.data += -alpha * param.grad

        # #We're resetting the gradient of loss wrt each parameter for every loop
        param.grad = 0




#Testing Accuracy
prediction = []
for i in x_test:
    y_pred = model(i).data
    if y_pred >= 0:
        prediction.append(1.0)
    else:
        prediction.append(-1.0)

count = 0
for i in range(len(prediction)):
    if prediction[i] == y_test[i]:
        count += 1

accuracy = (count/len(y_test))*100

print(f"Accuracy is {accuracy} %")



#Plotting loss vs epoch graph
plt.plot(range(len(losses)),losses)
plt.xlabel("Epochs")
plt.ylabel(f"Loss (Mean Squared Error)")
plt.title("Training Loss vs. Epochs")
plt.grid(True)
plt.savefig("loss_curve.png")
plt.show()