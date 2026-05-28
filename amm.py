class AMM:
    def __init__(self):
        self.tokenA = 0
        self.tokenB = 0
        self.fee_percent = 0.3

    def add_liquidity(self, amountA, amountB):
        self.tokenA += amountA
        self.tokenB += amountB

        print("\nLiquidity Added Successfully!")
        self.show_reserves()

    def swap_A_for_B(self, amountA_in):
        fee = amountA_in * (self.fee_percent / 100)
        amountA_in_after_fee = amountA_in - fee

        k = self.tokenA * self.tokenB

        new_tokenA = self.tokenA + amountA_in_after_fee
        new_tokenB = k / new_tokenA

        amountB_out = self.tokenB - new_tokenB

        self.tokenA = new_tokenA
        self.tokenB = new_tokenB

        print(f"\nFee Charged: {fee:.2f} TokenA")
        print(f"Swapped {amountA_in} TokenA for {amountB_out:.2f} TokenB")

        self.show_reserves()

    def swap_B_for_A(self, amountB_in):
        fee = amountB_in * (self.fee_percent / 100)
        amountB_in_after_fee = amountB_in - fee

        k = self.tokenA * self.tokenB

        new_tokenB = self.tokenB + amountB_in_after_fee
        new_tokenA = k / new_tokenB

        amountA_out = self.tokenA - new_tokenA

        self.tokenA = new_tokenA
        self.tokenB = new_tokenB

        print(f"\nFee Charged: {fee:.2f} TokenB")
        print(f"Swapped {amountB_in} TokenB for {amountA_out:.2f} TokenA")

        self.show_reserves()

    def show_reserves(self):
        print(f"TokenA Reserve: {self.tokenA:.2f}")
        print(f"TokenB Reserve: {self.tokenB:.2f}")


amm = AMM()

amm.add_liquidity(1000, 1000)

amm.swap_A_for_B(100)

amm.swap_B_for_A(50)