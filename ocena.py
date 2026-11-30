def ocen_ruch(sekret, proba):
    dokladne = 0
    złe_miejsce = 0

    sekret_kopia = list(sekret)
    proba_kopia = list(proba)

    for i in range(len(sekret_kopia) - 1, -1, -1):
        if proba_kopia[i] == sekret_kopia[i]:
            dokladne += 1
            del sekret_kopia[i]
            del proba_kopia[i]

    for cyfra in proba_kopia:
        if cyfra in sekret_kopia:
            złe_miejsce += 1
            sekret_kopia.remove(cyfra)

    return dokladne, złe_miejsce
