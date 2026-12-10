products = {
    "Ноутбук": {"price": 50000, "sold": 15},
    "Мышь": {"price": 1000, "sold": 45},
    "Клавиатура": {"price": 2500, "sold": 30},
    "Монитор": {"price": 30000, "sold": 8}
}

# 1. Самый продаваемый товар
best_seller = max(products, key=lambda name: products[name]["sold"])
print("Самый продаваемый товар:", best_seller)

# 2. Общая выручка магазина: цена * количество
total_revenue = 0
for name, info in products.items():
    total_revenue += info["price"] * info["sold"]
print("Общая выручка магазина:", total_revenue, "руб.")

# 3. Товар с наибольшей выручкой
revenues = {}
for name, info in products.items():
    revenues[name] = info["price"] * info["sold"]

top_product = max(revenues, key=revenues.get)
print("Товар, принёсший наибольшую выручку:", top_product, f"({revenues[top_product]} руб.)")
