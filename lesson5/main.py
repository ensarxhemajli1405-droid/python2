def pershendetja(emri):
    print('pershendetja',emri)

    pershendetja('orges')
    pershendetja('jon')
    pershendetja('enes')

def shuma(num1,num2,num3):
    totali = num1+num2+num3
    print(totali)

shuma(30,40,50)




def avarage(gjuhesh,gjeo,matematik,kimia):

    totali = gjuhesh + gjeo + matematik + kimia
    nota_mesatare = totali / 5
    message = f"ensar kjo eshte mesatarja juaj: {nota_mesatare}"
    print(message)


avarage(5,5,5,5,)


def votimi(age,nationality):
    if age >= 18:
        if nationality == "kosovare":
            print(f"U are {age} years old and your nationality is {nationality}")
        else:
            print(f"you are {age} years old and your nationality is {nationality}")