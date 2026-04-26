orders = [
    {"order_id": "O001", "store_id": "S1", "status": "completed", "total": 100.00},
    {"order_id": "O002", "store_id": "S2", "status": "pending", "total": 50.00},
    {"order_id": "O003", "store_id": "S1", "status": "completed", "total": 150.00},
    {"order_id": "O004", "store_id": "S3", "status": "completed", "total": 200.00},
    {"order_id": "O005", "store_id": "S2", "status": "completed", "total": 75.00},
]

# Lihat data
print("1. " + orders[0]["store_id"] + "\n")

# menambah field baru
for order in orders:
    order["processed"] = True
print("2. " + str(orders[0]) + "\n")

# ubah data
orders[0]["total"] = 120.00
print("3. " + str(orders[0]["total"]) + "\n")



# filter
completed_orders = [order for order in orders if order["status"] == "completed"]
print("4. " + str(completed_orders) + "\n")

totals = [order["total"] for order in completed_orders]
print("5. " + str(totals) + "\n")   


# grouping
grouped = {}

for order in completed_orders:
    store_id = order["store_id"]

    if store_id not in grouped:
        grouped[store_id] = {
            "total_orders": 0,
            "total_revenue": 0.0
        }

    grouped[store_id]["total_orders"] += 1
    grouped[store_id]["total_revenue"] += order["total"]
    
print("6. " + str(grouped) + "\n")



from collections import defaultdict

grouped = defaultdict(lambda: {"total_orders": 0, "total_revenue": 0.0})

for order in completed_orders:
    store_id = order["store_id"]
    grouped[store_id]["total_orders"] += 1
    grouped[store_id]["total_revenue"] += order["total"]

print("7. " + str(dict(grouped)) + "\n")



response = {
    "status": "success",
    "data": grouped
}
print("8. " + str(response) + "\n")

total_all = sum(order["total"] for order in completed_orders)
print("9. " + str(total_all) + "\n")