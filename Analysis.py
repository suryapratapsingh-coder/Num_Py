import pandas as pd
import numpy as np

data = pd.read_csv("student_performance.csv")
# print(data.head())
# data.info()

# print(data.shape)
# print(data.columns)


# print(data.isnull().sum())

print("\n Create Total_Marks and Average_Marks")
data['Total_Marks'] = data[['Maths','Science','English']].sum(axis=1)
data['Average_Marks'] = data['Total_Marks'] / 3
print(data.head(1))
# print(data.head(2))



print("\n Find student with highest total marks")
print(data.loc[data['Total_Marks'].idxmax()])




print("\n Count Pass vs Fail students")
print(data['Final_Result'].value_counts())
print(data.tail(1))



print("\n Find average marks,max,min subject-wise")
print("\n",data[['Maths','Science','English']].mean())
print("\n",data[['Maths','Science','English']].max())
print("\n",data[['Maths','Science','English']].min())




print("\n Gender-wise average performance")
print(data.groupby('Gender')['Average_Marks'].mean())




print("\n Attendance impact (Students with attendance > 85%)")
print(data[data['Attendance_Percent'] > 85])




print("\n Top 5 students by average marks")
print(data.sort_values(by='Average_Marks', ascending=False).head(5))



print("\n Students who studied less than 2 hours & failed")
print(data[(data['Study_Hours'] < 2) & (data['Final_Result'] == 'Fail')])




# numpy array creating

marks_array = data[['Maths','Science','English']].to_numpy()
print(marks_array)



print("\n Find mean, max, min marks using NumPy")
print(np.mean(marks_array))
print(np.max(marks_array))
print(np.min(marks_array))




print("\n Subject-wise average using NumPy")
print(np.mean(marks_array, axis=0))




print("\n Find students scoring above class average")
# class_avg = np.mean(data['Average_Marks'])
# print(data[data['Average_Marks'] > class_avg])
avg_class=np.mean(marks_array)
print(data[data["Average_Marks"]>avg_class])




print("\n Create Pass = 1, Fail = 0 using NumPy")
data['Result_Num'] = np.where(data['Final_Result']=='Pass',1,0)
print(data.head(1))

print("\n Create Persentage Column for all Student")
total_subject_marks = np.sum(marks_array, axis=1)
# print(total_subject_marks)
data["percentage"] = (total_subject_marks/300)*100
print(data.head(2))
# data.info()




print("\n Identify weak students (Average < 50)")
print(data[data['Average_Marks'] < 50])

# print(data.describe())


