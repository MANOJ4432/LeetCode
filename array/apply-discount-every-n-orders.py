class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n=n
        self.discount=discount
        self.products=products
        self.prices=prices
        self.hm={}
        for i in range(len(products)):
            self.hm[self.products[i]]=float(self.prices[i])
        # id -> price
        self.customer_count=0

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.customer_count+=1
        bill_amount=0
        for i in range(len(product)):
            bill_amount+=self.hm[product[i]]*amount[i]
        if self.customer_count==self.n:
            bill_amount=((100-self.discount)/100)*bill_amount
            self.customer_count=0
        return bill_amount



# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)