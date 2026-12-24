"""
Projeto: Calculadora de Médias - UNINTER (Ciência da Computação)
Autor: Estudante de Ciência da Computação (UNINTER)
Objetivo: Calcular a média ponderada de uma disciplina EAD utilizando
as notas de APOL 1, APOL 2 e Prova Mista/Presencial, informando se o
aluno foi aprovado ou precisará de Exame Final.
"""

def ler_nota(nome_avaliacao):
    while True:
        try:
            nota = float(input(f"Digite a nota da {nome_avaliacao} (0 a 100): ").replace(",", "."))
            if 0 <= nota <= 100:
                return nota
            print("⚠️ A nota deve estar entre 0 e 100. Tente novamente.")
        except ValueError:
            print("⚠️ Entrada inválida! Digite apenas números.")

def calcular_media_uninter(apol1, apol2, prova_objetiva, prova_discursiva=None):
    # Modelo padrão com pesos comuns: APOL 1 (15%), APOL 2 (15%), Prova (70%)
    if prova_discursiva is not None:
        media_prova = (prova_objetiva * 0.4) + (prova_discursiva * 0.6)
    else:
        media_prova = prova_objetiva

    media_final = (apol1 * 0.15) + (apol2 * 0.15) + (media_prova * 0.70)
    return media_final

def exibir_resultado(disciplina, media):
    print("\n" + "=" * 50)
    print(f"RESULTADO: {disciplina.upper()}")
    print("=" * 50)
    print(f"Média Final Estimada: {media:.1f}")

    if media >= 70:
        print("Situação: ✅ APROVADO por média!")
    elif media >= 30:
        nota_exame = 100 - media
        print("Situação: ⚠️ EXAME FINAL")
        print(f"Nota necessária no exame para aprovação: {nota_exame:.1f}")
    else:
        print("Situação: ❌ REPROVADO (RCP / Refazer disciplina)")
    print("=" * 50)

def main():
    print("--- Simulador de Médias UNINTER ---")
    disciplina = input("Nome da disciplina: ").strip() or "Disciplina"
    
    apol1 = ler_nota("APOL 1")
    apol2 = ler_nota("APOL 2")
    
    tem_discursiva = input("A prova possui parte discursiva (Prova Mista)? (s/n): ").strip().lower()
    if tem_discursiva == "s":
        p_obj = ler_nota("Prova Objetiva")
        p_disc = ler_nota("Prova Discursiva")
        media = calcular_media_uninter(apol1, apol2, p_obj, p_disc)
    else:
        p_unica = ler_nota("Prova")
        media = calcular_media_uninter(apol1, apol2, p_unica)
        
    exibir_resultado(disciplina, media)

if __name__ == "__main__":
    main()
