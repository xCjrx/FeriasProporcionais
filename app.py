# Sistema de cálculo de férias proporcionais
while True:
    salarioMensal = float(input("Qual o salário mensal?"))
    mesesTrabalhados = int(input("Qual a quantidade de meses trabalhados?"))
    feriasProporcionais = (salarioMensal / 12) * mesesTrabalhados
    print(feriasProporcionais)
    