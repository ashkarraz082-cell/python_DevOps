class product:
    def __init__(self, type, brand):
        self.type = type
        self.brand = brand

    def calculate_price(self, price, month):
     discount_1 = 0.1
     discount_2 = 0.2
     if month == 12:   
            price_after_discount = price - (price * discount_1)
     elif month == 1:
            price_after_discount = price - (price * discount_2)
     else:
                price_after_discount = price
     return price_after_discount
        