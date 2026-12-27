free_hours =2
rate = 2
daily_cap = rate*5
min_len = 9
max_len =min_len+4
def parking_fee (hours):
    if hours <= free_hours:
        return 0
    fee = rate*(hours - free_hours)
    if fee > daily_cap:
        fee = daily_cap
    return fee    
def is_valid_code(code):
    if len(code)< min_len:
        return False
    if len(code)>max_len:
        return False
    if "" in code :
        return False
    return True
def member_discount(visit):
    
    if visit >=6 :
        dis_count=10
        return dis_count 
    else:
        dis_count=0
        return dis_count