import pandas

data = pandas.read_csv(r"C:\Users\marty\OneDrive\Desktop\100 Days of python\Weather\weather_data.csv")
data_dict = data.to_dict()
print(data_dict)

temp_list = data["condition"].to_list()
print(temp_list)

