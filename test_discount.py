from parking import member_discount
def test_discount_51 ():
    assert member_discount(6)==10

def test_discount_52 ():
    assert member_discount(5)==0

def test_discount_53 ():
    assert member_discount(12)==10

def test_discount_54 ():
    assert member_discount(0)==0


