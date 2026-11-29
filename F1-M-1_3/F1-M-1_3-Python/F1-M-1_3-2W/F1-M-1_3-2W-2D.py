import  numpy as np

A = np.array([[1, 2], [0, 1]])
B = np.array([[0, 1], [1, 0]])
AB = A@B
BA = B@A
print("AB matrix")
print(AB)
print("BA matrix")
print(BA)

AB2 = A*B
print("A@B matrix ile A*B arasında ki farkı görmek")
print(AB2)

dt_a = np.array([[3, 1], [0, 2]])
print("dt_a determinant")
print(np.linalg.det(dt_a))
dt_b = np.array([[2, 4], [1, 2]])
print("dt_b determinant")
print(np.linalg.det(dt_b))
dt_c = np.array([[0, -1], [1, 0]])
print("dt_c determinant")
print(np.linalg.det(dt_c))
dt_d = np.array([[1, 2], [3, 4]])
print("dt_d determinant")
print(np.linalg.det(dt_d))

theta = np.radians(45)
R = np.array([[np.cos(theta), -np.sin(theta)], [np.sin(theta), np.cos(theta)]])
print("45 Derece dönme mastrisi: ")
print(R)

R_DT = np.linalg.det(R)
print("45 Derecenin determinantı")
print(R_DT)

import  numpy as np

A = np.array([[1, 2], [0, 1]])
B = np.array([[0, 1], [1, 0]])
AB = A@B
BA = B@A
print("AB matrix")
print(AB)
print("BA matrix")
print(BA)

AB2 = A*B
print("A@B matrix ile A*B arasında ki farkı görmek")
print(AB2)

dt_a = np.array([[3, 1], [0, 2]])
print("dt_a determinant")
print(np.linalg.det(dt_a))
dt_b = np.array([[2, 4], [1, 2]])
print("dt_b determinant")
print(np.linalg.det(dt_b))
dt_c = np.array([[0, -1], [1, 0]])
print("dt_c determinant")
print(np.linalg.det(dt_c))
dt_d = np.array([[1, 2], [3, 4]])
print("dt_d determinant")
print(np.linalg.det(dt_d))

#KISA YAZIM
matrices = {
    "a": np.array([[3, 1], [0, 2]]),
    "b": np.array([[2, 4], [1, 2]]),
    "c": np.array([[0, -1], [1, 0]]),
    "d": np.array([[1, 2], [3, 4]]),
}
for name, m in matrices.items():
    print(name, round(np.linalg.det(m), 6))

theta = np.radians(45)
R = np.array([[np.cos(theta), -np.sin(theta)], [np.sin(theta), np.cos(theta)]])
print("45 Derece dönme mastrisi: ")
print(R)

R_DT = np.linalg.det(R)
print("45 Derecenin determinantı")
print(R_DT)

R_POINT = np.array([1, 0])

R_3 = R @ R_POINT
print("(1, 0) ı nereye götürdüğüne bakalım:")
print(R_3)


R_REVERS = np.array([[2, 4], [1, 2]])

R_REVERS_INV = np.linalg.inv(R_REVERS)
print("Matrisin tersinin almayı kontrol edelim:")
print(R_REVERS_INV)#Hata verdi bir matrisin tersinin alabilmek için determinantının sıfırdan farklı olması gerekir.

R_POINT = np.array([1, 0])

R_3 = R @ R_POINT
print("(1, 0) ı nereye götürdüğüne bakalım:")
print(R_3)


R_REVERS = np.array([[2, 4], [1, 2]])

R_REVERS_INV = np.linalg.inv(R_REVERS)
print("Matrisin tersinin almayı kontrol edelim:")
print(R_REVERS_INV)#Hata verdi bir matrisin tersinin alabilmek için determinantının sıfırdan farklı olması gerekir.