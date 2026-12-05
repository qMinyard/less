money = 0
moneyPerClick = 1
def onClick()-> int:  # возращает какое количство денег прибавилось
    money += moneyPerClick
    print(money)
def multiplier(plier)-> None:   #функция чтобы увеличить множитель, в аргумент количество на какое умножить
    MoneyPerClick *= plier