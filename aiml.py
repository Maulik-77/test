# # import pandas as pd
# # data={
# #     'name':['pavan','yash','rohit'],
# #     'age':[22,23,None],
# #     'salary':[50000,60000,None]
# #  }
# # df=pd.DataFrame(data)
# # print(df)
# # print("hiiiiiiii")
# # print(df.isnull().sum())



# # df['age'].fillna(df['age'].mean(),inplace=True)

# # df['salary'].fillna(df['salary'].mean(),inplace=True)

# # print(df)


# from sklearn.preprocessing import LabelEncoder
# import pandas as pd
# # df=pd.read_csv("sample.csv")

# # df_label=df.copy()

# # le=LabelEncoder()
# # df_label['Gender_encoded'] = le.fit_transform(df_label['Gender'])
# # # df_label['Passed_encoded'] = le.fit_transform(df_label['passed'])
# # print('\n Label encodede data')
# # print(df_label[['Name','Gender','Gender_encoded']])


# # df_encoded=pd.get_dummies(df,columns=['City'])
# # print('\n One hot encoded data')
# # print(df_encoded.head())

# # df_label['City_encoded']=le.fit_transform(df_label['City'])
# # print('\n Label encoded data')
# # print(df_label[['Name','City','City_encoded']])



# from sklearn.preprocessing import StandardScaler, MinMaxScaler
# from sklearn.model_selection import train_test_split



# data = {
#     'Hours':[1,2,3,4,5],
#     'score':[40,50,60,70,80]
# }
# df=pd.DataFrame(data)
# standard_scaler=StandardScaler()
# standard_scaled=standard_scaler.fit_transform(df)


# print(pd.DataFrame(standard_scaled,columns=['Hours','score']))

# minmax_scaler=MinMaxScaler()
# minmax_scaled=minmax_scaler.fit_transform(df)

# print("\n minmaxoutput")

# print(pd.DataFrame(minmax_scaled,columns=['Hours','score']))


# x=df[['Hours']]
# y=df[['score']]


# x_train,x_test,y_train,y_test = train_test_split(x,y,test_size=0.2,random_state=42)

# print("training data")
# print(x_train)
# print(x_test)

# from sklearn.linear_model import LinearRegression,LogisticRegression

# model=LinearRegression()
# x=[[1],[2],[3],[4],[5]]
# y=[40,50,65,75,90]

# model.fit(x,y)

# hours=float(input("enter how many hours you studies= "))

# predicted_hours=model.predict([[hours]])
# print(f"based on your hours{hours} you may score around {predicted_hours}")

# from sklearn.linear_model import LogisticRegression

# x = [[1],[2],[3],[4],[5]]
# y = [0,0,1,1,1]

# model = LogisticRegression()

# model.fit(x, y)

# hours = float(input("Enter your study hours: "))

# result = model.predict([[hours]])[0]

# if result == 1:
#     print("passed")
# else:
#     print("failed")




# from sklearn.linear_model import LinearRegression
# import pandas as pd

# # Load CSV
# df = pd.read_csv("1.csv")

# # Use EXACT column names
# X = df[['Exprience']]     # feature
# y = df['Salary']          # target

# # Train model
# model = LinearRegression()
# model.fit(X, y)

# # Predict
# exp = float(input("Enter Experience: "))
# predicted = model.predict([[exp]])

# print("Predicted Salary =", predicted[0])


# from sklearn.linear_model import LinearRegression
# import pandas as pd

# df=pd.read_csv("1.csv")

# x=df[['Exprience']].values
# y=df['Salary']

# model=LinearRegression()

# model.fit(x,y)

# exp=float(input("input a number: "))
# p=model.predict([[exp]])

# print(p[0])


# from sklearn.neighbors import KNeighborsClassifier
# import pandas as pd
# x=[[100,7],
#    [200,7.5],
#    [300,8], 
#    [400,8.5],
#     [500,9],
#     [600,9.5]
#    ]
# #0= apple 1=orange
# y=[0,0,0,1,1,1]
# model=KNeighborsClassifier(n_neighbors=3)
# model.fit(x,y)

# weight=float(input("enter weight of the fruit: "))
# size=float(input("enter size of the fruit: "))
# result=model.predict([[weight,size]])[0]

# if result==0:
#     print("apple")
# else:
#     print("orange")



# from sklearn.linear_model import LinearRegression
# import pandas as pd     
# df=pd.read_csv("Exam_Score_Prediction.csv")

# x=df[['study_hours']].values
# y=df['exam_score']
# model=LinearRegression()
# model.fit(x,y)
# study_hours=float(input("enter study hours: "))
# predicted_score=model.predict([[study_hours]])
# print(f"based on your study hours {study_hours} you may score around {predicted_score}")


# from sklearn.linear_model import LinearRegression
# import pandas as pd

# df=pd.read_csv("2.csv")

# x=df[['Experience']].values
# y=df['Salary']

# model=LinearRegression()
# model.fit(x,y)

# exprience=float(input("enter experience: "))
# predicted_sal=model.predict([[exprience]])
# print(f"based on your experience {exprience} you may get salary around {predicted_sal}")

# from sklearn.tree import DecisionTreeClassifier

# x=[
#     [7,2],
#     [8,3],
#     [9,8],
#     [10,9]
# ]

# y=[0,0,1,1]
# model=DecisionTreeClassifier()

# model.fit(x,y)

# size=float(input("enter size of fruit: "))
# shade=float(input("enter size of shade: "))

# result= model.predict([[size,shade]])[0]

# if result == 0:
#     print("apple")
# else:
#     print("orange")


s="hello"
a=s[::-1]
print(a)