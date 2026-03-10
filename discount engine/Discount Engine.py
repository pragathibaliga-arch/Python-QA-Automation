class CheckoutPage:
    def __init__(self,price):
        self.price=price

    def apply_discount(self,percent):
        if 0<=percent<=100:
            final_price = self.price - ((percent / 100) * self.price)
            return final_price
        else:
            raise ValueError(f'invalid discount {percent}')

def test_discount_engine():
    page=CheckoutPage(2000)

    # TC-01: 10%
    assert page.apply_discount(10)==1800,"TC01 FAILED"

    #TC02: 0%
    assert page.apply_discount(0)==2000,"TC02 FAILED"

    #TC03: 100%
    assert page.apply_discount(100)==0,"TC03 FAILED"

    print("ALL DISCOUNT TEST CASES PASSED!")

test_discount_engine()





