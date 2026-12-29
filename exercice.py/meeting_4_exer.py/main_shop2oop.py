from date import date
from product import product
month_1, month_now = date.get_month_in_digits()
product_1 = product("phone", "samsung")
current_price = product_1.calculate_price(1000, month_now)
print(f"Current price after discount: {current_price}")
current_price_january = product_1.calculate_price(1000, month_1)
print(f"Price in January: {current_price_january}")
