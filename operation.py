import json
import statistics
import pandas as pd



with open ("worker.json","r") as f:
    data=json.load(f)

# name in titel format

for i in data:
    i["name"]=i["name"].title()
    
     
# email changes into None to str format

for i in data:
    if i["email"]== None :
        i["email"]="N/A"
        

#conversion email into lower()
for i in data:
    i["email"]=i["email"].lower()  
    

# remove all unwanted sapces form email
for i in data:
    i["email"]=i["email"].strip()
    

#Null value convering into unknown in department
for i in data:
    if i["department"]==None:
        i["department"]="Not Available"

#salary conversion null to employees avg salary  
for i in data:
    if i["salary"] is None: 
        i["salary"] = 0


l1 = []
for i in data:
    
    if i["salary"] != 0:
        l1.append(i["salary"])


avg = int(statistics.mean(l1)) 


for i in data:
    if i["salary"] == 0:
        i["salary"] = avg
    
                


# replacing all null joining date date note provided
for i in data:
    if i["joining_date"]==None:
        i["joining_date"]="Date Not Available" 
    # print(i["joining_date"])        

for i in data:
    if "@" not in i["email"]:
        i["email"]="invalid email"
        
#==============================================
#salary INCREMENTATION;
for i in data:
    i["New salary"]=i["salary"]*1.1
    i["New salary"]=int(i["New salary"])
    
    

#==============================================
#incremented salary
for i in data:
    i["incremented Amount"]=i["New salary"]-i["salary"]  
    

data=pd.DataFrame(data)    
filtered_json=data.to_json(orient="records",indent=4)
with open("filtered_emp.json","w") as file:
    file.write(filtered_json)
print("Filtered Employees file is saving...............")



   




