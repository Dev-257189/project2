import pandas as pd
di={"Name":["devkumar","ankit","sarthak"],
    "Roll_no":[1,2,3],
    "Branch":["CSE","AIML","CST"]}
s1=pd.DataFrame(di,[1,2,3])
s1.to_csv("mydata.csv")
print(s1)
