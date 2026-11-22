import pickle
import numpy as np

# Read image data from dumped pickle
data_fname = 'clothes.pkl'

with open(data_fname,'rb') as data_file:
    x_train = pickle.load(data_file)
    y_train = pickle.load(data_file)
    x_test = pickle.load(data_file)
    y_test = pickle.load(data_file)

def my_cl_acc(pred, gt):
    """
    Calculates the accuracy of the prediction and ground truth.
    """
    accuracy = np.mean(pred == gt)
    return accuracy

def my_1nn(x_train, y_train, x_test):
    """
    Predicts the class label of each image in the
    test set based on the training data.
    """
    # Reshaping the sets into vectors
    x_train = x_train.reshape(x_train.shape[0], -1).astype('float32')
    x_test = x_test.reshape(x_test.shape[0], -1).astype('float32')
    y_pred = []

    #Going through each test picture and comparing them to all training pics
    for test_pic in x_test:
        #Calculating the distance between training picture and test picture
        subtraction = x_train - test_pic
        distance = np.linalg.norm(subtraction, axis=1)

        #Finding the closest picture's index and getting the prediction
        best_index = np.argmin(distance)
        prediction = y_train[best_index]

        y_pred.append(prediction)
    return y_pred

#Reshaping the sets into vectors
x_train = x_train.reshape(x_train.shape[0], -1).astype('float32')
x_test = x_test.reshape(x_test.shape[0], -1).astype('float32')

pred = my_1nn(x_train, y_train, x_test)
acc = my_cl_acc(pred, y_test)
print(f'1-NN classification accuracy is {acc:.2f}')
