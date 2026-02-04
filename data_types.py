#what is data type?
# > a data tpye tells python: "what king of values is this?"

# 1. int - whol numbers
a = 20
b = 30
c = a+b 
print("the ans is ",c)
 #use for: counting,age,salary,ram size,cpu cores.

 # 2 float - Decimal Numbers
price = 99.75
discount = 29.68
total= price-discount
print("your total amount is ", total)

#used for percentage,money,temperature measurement.

# 3.str - "string " text /words.
name = "Abhishek"
age = int(input("enter your age  ."))
print(age)
#Everything inside "quotes" is string.



# 4. bool - True or False
is_admin = True
server_running = False

print("server is running?", server_running)
print("i am admin?",is_admin)

# 5. List :> collection of many values

servers = ["amazon","google_cloud","utho_cloud"]
number = [12,30,90]

print("show working servers >",servers)
print("working server code numbers",number)
print("which server running in asia",servers[0],"what is server code number",number[0])
print("which server running in pakistan",servers[1],"what is server code number",number[1])
print("which one is indian cloud server?",servers[2],"what is server code number",number[2])

# 6.tuple :> fixed list (cannot change)
ports = (22,80,443)
name = ("SSH","HTTP","HTTPS")

print("print port numbers",ports)
print("print port names",name)

# 7.set unique values only 
user = {"admin", "root", "ubuntu"}
emp_id = {111,223,112}
print(user,emp_id)

# dict - key : value pair (very important)
server = {
    "name": "upi_backend",
    "ip": "192.168.0.10",
    "status": "active"
}
print("server status",server["status"])
print("what is server ip",server["ip"])
print("upi server status >>", server)
