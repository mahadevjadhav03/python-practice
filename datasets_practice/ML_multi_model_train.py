# bank-marketing dataset

# importing libraries 
from sklearn.datasets import fetch_openml


# loading dataset
data = fetch_openml(name="bank-marketing",version=1,as_frame=True)
print(data)
