from parking import parking_fee , is_valid_code
def test_parking_fee_100():
    assert parking_fee(1)==0 

def test_parking_fee_101():
    assert parking_fee(2)==0 
    
def test_parking_fee_102():
    assert parking_fee(3)==2 

def test_parking_fee_103():
    assert parking_fee(4)==4 

def test_parking_fee_104():
    assert parking_fee(6)==8  

def test_parking_fee_105():
    assert parking_fee(7)==10 
    
def test_parking_fee_106():
    assert parking_fee(8)==10     




def test_is_valid_code_11():
    assert is_valid_code("dfgdghgg") is False

def test_is_valid_code_12():
    assert is_valid_code("123456789") is False

def test_is_valid_code_13():
    assert is_valid_code("") is False

def test_is_valid_code_14():
    assert is_valid_code("abcdefghi12") is False

def test_is_valid_code_15():
    assert is_valid_code("12345678910") is False

def test_is_valid_code_16():
    assert is_valid_code("") is False

