a = int(input('Colombian pesos:'))
change_dollar_a = (0.00029)#we using change currency for the operation of pesos to dollar
b = int(input('Peruvian soles:'))
change_dollar_b = (0.29)
c = int(input('Brazilian reais:'))
change_dollar_c=(0.18)
Total_d = (a * change_dollar_a + b * change_dollar_b + c * change_dollar_c)#Here, we add and multiply the dollar value by the reference currency.
print ('change:', Total_d)#Total money change of pesos to dollar of all after the foregoing
