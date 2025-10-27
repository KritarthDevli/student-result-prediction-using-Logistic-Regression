from sklearn.linear_model import LogisticRegression
X=[[1],[2],[3],[4],[5]]
y=[0,0,1,1,1]
model=LogisticRegression()
model.fit(X,y)
hours=float(input("ENTER NUMBER OF HOUR YOU STUDIES :"))
result=model.predict([[hours]])
if result==1:
    print(f"Based on {hours} , you are likely yo pass ")
else:
    print(f"Based on {hours} , you might fail")
