orders = []

for i in range(1, 6):
    order = input(f"Enter Order {i}: ")
    orders.append(order)

print(f"Original Orders: {orders}")
additional_order = input(f"Enter additional order: ")
orders.append(additional_order)

print(f"Updated Orders: {orders}")
priority_order = input(f"Enter priority order: ")
orders.insert(0, priority_order)

print(f"Updated Orders: {orders}")

search_order = input("\nSearch for an order: ")
if search_order in orders:
    print(f"Number of Occurrences: {orders.count(search_order)}")
    print(f"First Index: {orders.index(search_order)}")
else:
    print(f"Order not found.")


remove_order = input("\nEnter order to cancel: ")
if remove_order in orders:
    orders.remove(remove_order)
    print(f"Updated Orders: {orders}")
else:
    print(f"Order not found.")

last_removed = orders.pop()
print(f"\nLast Order Removed: {last_removed}")

orders.sort()

print("\n===== FINAL ORDER REPORT =====")
print(f"Orders: {orders}")
print(f"Total Remaining Orders: {len(orders)}")