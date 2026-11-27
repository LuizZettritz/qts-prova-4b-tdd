LIMITE_ATRASO_LEVE = 7
VALOR_DIARIA_LEVE = 1.5
VALOR_DIARIA_GRAVE = 3.0
TAXA_FIXA_GRAVE = 5.0

def calcular_multa_atraso(dias_atraso: int, perfil_leitor: str = "aluno") -> float:
    if dias_atraso <= 0:
        return 0.0
    elif dias_atraso <= 7:

        return dias_atraso * 1.50

        pass
    else:

        dias_atraso * 3.00 + 5.00

        pass
