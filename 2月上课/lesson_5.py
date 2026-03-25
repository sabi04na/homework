"""Магические методы - относится все встроеные методы,они относится к классам,прописывают их в класса и их отличие
1. как они записываются- 2 нижних подчеркивания и 2 в конце и вот __init__ это один из
2."""

class Money:
    def __init__(self,amount,currency='KGS'):
        self.amount = amount
        self.currency = currency

    def __str__(self):
        return f"<Money obj amount={self.amount} currency={self.currency}>"


    #equal
    def __eq__(self,other):
        print("OTHER in eq:",other)
        if self.amount == other.amount:
            return True
        else:
            return False

# self-это тот который слевой стороны, other-это тот котрый c правой стороны

#gt -> greater than ">"
#gte -> greater than or equal ">="
#lt -> less than "<"
#lte -> greater than or equal "<="
    def __gt__(self,other):
        if self.amount > other.amount:
            return True
        else:
            return False
        ### one line ###
        #return self.amount > oter.amount

    def __add__(self,other):
       new_amount = self.amount + other.amount
       return Money(new_amount,other.currency)
       return new_money

money_igor = Money(100)
money_artur = Money(200)
print(money_igor)
print(money_igor== money_artur)
print(money_artur > money_artur)
total_money = money_igor + money_artur
print(total_money)



