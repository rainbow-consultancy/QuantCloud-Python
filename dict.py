# dictionary -> dict (key-value pair data)

# Ex: 
    
#     employee = {
#         "emp_id": 123,
#         "emp_name": "Aravind",
#         "age": 30,
#         "projects": ["Ebay", "Walmart", "Castco"],
#         "address": {
#             "primary_address": "Ongole",
#             "current_address": "Bangalore"
#         },
#         "is_active": True 
#     }

employee = {
    "emp_id": 123,
    "emp_name": "Aravind",
    "age": 30,
    "projects": ["Ebay", "Walmart", "Castco"],
    "address": {
        "primary_address": "Ongole",
        "current_address": "Bangalore"
    },
    "is_active": True 
}

# print(employee["address"])
# print(f"current_address: {employee["address"]["current_address"]}")

# print(employee["projects"])
# print(employee["projects"][-1])
# print(employee["projects"][0])

employee["age"] = 29
employee["projects"] = ["Ebay", "Walmart"]
employee["address"]["current_address"] = "Hyderabad"
employee.pop("is_active")
employee["department"] = "IT"
