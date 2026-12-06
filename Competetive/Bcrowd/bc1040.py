N1, N2, N3, N4 = map(float, input().split())

N1 = N1 * 2
N2 = N2 * 3
N3 = N3 * 4
N4 = N4 * 1

average = (N1 + N2 + N3 + N4) / 10

if average >= 7:
    print("Media: {:.1f}\nAluno aprovado.".format(average))
elif average < 5:
    print("Media: {:.1f}\nAluno reprovado.".format(average))
elif 5 <= average <= 6.9:
    print("Media: {:.1f}\nAluno em exame.".format(average))
    exam = float(input())
    print("Nota do exame: {:.1f}".format(exam))
    average = (average + exam) / 2
    if average >= 5:
        print("Aluno aprovado.\nMedia final: {:.1f}".format(average))
    else:
        print("Aluno reprovado.\nMedia final: {:.1f}".format(average))
