
lst_vendas = []
resposta = 's'
venda = 1
tentativa = 1


while resposta != 'n':
    try:
        valor = float(input(f'Informe a {venda}° venda: '))

    except ValueError:
        print('Erro! Informe apenas números')
    except KeyboardInterrupt:
        print('Usuário encerrou')
        break
    else:
        lst_vendas.append(valor)
        resposta = input('Quer continuar [s/n]?')[0].lower()
    finally:
        print(f'Tentativa {tentativa}')
        tentativa += 1
        venda += 1

    print('Operação finalizada')