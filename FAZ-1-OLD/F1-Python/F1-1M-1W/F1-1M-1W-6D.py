def matris_uygular(matris, vektor):
    ilk_stun = [matris[0][0], matris[1][0]]
    ikinci_stun = [matris[0][1], matris[1][1]]
    vektor_sonuc_ilk = [vektor[0] * ilk_stun[0], vektor[0] * ilk_stun[1]]
    vektor_sonuc_ikinci = [vektor[1] * ikinci_stun[0] , vektor[1] * ikinci_stun[1]]
    vektor_sonuc = [vektor_sonuc_ilk[0] + vektor_sonuc_ikinci[0], vektor_sonuc_ilk[1] + vektor_sonuc_ikinci[1]]
    return vektor_sonuc
#CLAUDE
def uygula(matris, vektor):
    x, y = vektor
    return [
        matris[0][0] * x + matris[0][1] * y,
        matris[1][0] * x + matris[1][1] * y,
    ]

print(matris_uygular([[3, 1], [0, 2]], [2, 1]))

#ORNEK matris hesaplama
import numpy as np

M = np.array([[2, 1],
              [0, 3]])
v = np.array([4, 1])

print(M @ v)   # [9 3]

def matris_uygula2(matris, vektor):
    M = np.array(matris)
    v = np.array(vektor)
    return  M @ v

print("Görev 2 ve 3")
print(matris_uygula2([[2, 0], [0, 2]], (2, 1)))
print(matris_uygula2([[0, -1], [1, 0]], (2, 1)))
print(matris_uygula2([[1, 0], [0, -1]], (2, 1)))
print(matris_uygula2([[1, 2], [2, 4]], (2, 1)))
