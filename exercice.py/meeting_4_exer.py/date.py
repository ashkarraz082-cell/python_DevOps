from datetime import datetime
class date:
    def get_month_in_digits():
        from datetime import datetime
        month_1 = datetime.replace(datetime.now(), month=1).month
        month_now = datetime.now().month
        return month_1, month_now
    def get_month_in_words():
        from datetime import datetime
        month_name_1 = datetime.replace(datetime.now(), month=1).strftime("%B") 
        month_name = datetime.now().strftime("%B")
        return month_name_1, month_name
