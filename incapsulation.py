class Computer:

    def __init__(self):
        self.__maxprice = 900

    def sell(self):
        print(f"Selling Price: {self.__maxprice}")

    def setMaxPrice(self, price):
        self.__maxprice = price


# create object
c = Computer()
c.sell()

# try to change the price directly (will NOT change)
c.__maxprice = 1000
c.sell()

# change the price using setter function
c.setMaxPrice(1000)
c.sell()
