def calculo_atingimento(v ,m ):
    r = v / m
    return r * 100
#try
#except 

for num in range(1, 4):
    try:
        venda = float(input('Informe o valor da venda: '))
        meta = float(input('Informe o valor da meta: '))
        resultado = calculo_atingimento(venda, meta)
    except (ValueError, TypeError):
        print('Erro!! Digite apenas números')
    except KeyboardInterrupt:
        print('Operação finalizada pelo usuário')
    except ZeroDivisionError:
        print('Erro!! A meta não pode ser zero')
    else:
        print(f'Resultado:{resultado}%')
    finally:
        print('Operação Finalizada!')


