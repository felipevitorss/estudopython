#style: 0, 1(negrito), 4 (sumblinhado), 7;\\\\\\\\\\\
#text: 30(branco), 31(vermelho), 32(verde), 33(amarelo), 34(azul), 35(roxo), 36(ciano), 37(cinza);
#back: 40(branco), 41(vermelho), 42(verde), 43(amarelo), 44(azul), 45(roxo), 46(ciano), 47(cinza);
#print('\033[7;33;44mOlá, mundo!\033[m')
n1 = float(input('Digite um valor qualquer: '))
n2 = float(input('Digite outro valor: '))
soma = n1 + n2
print('A soma dos valores \033[1;33m{}\033[m e \033[1;34m{}\033[m resulta em: \033[1;35m{}\033[m!'.format(n1,n2,soma))