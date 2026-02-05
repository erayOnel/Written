import numpy as np
from matplotlib import pyplot as plt


def dairesel_ayirma(
        veri,
        equal_ones = "A"
):


    degerler = np.array(veri, dtype=float)

    merkez = degerler.mean(axis=0)

    mesafeler = np.linalg.norm(degerler - merkez, axis=1)
    # Degerler numpy dizine cevrilir, her sütunun ortalaması alınıp "merkez" degeri bulunur, sonra her noktanın merkez noktasına olan uzaklıkları alınır ve "mesafeler" bulunur


    R = np.median(mesafeler)

    # Uzaklıkların medyanını yarıcap olarak alıyoruz

    A, B = [], []

    for (x, y), m in zip(degerler, mesafeler):
        if m < R:
            A.append((x, y))
        elif m > R:
            B.append((x, y))
        else:
            if equal_ones == "A":
                # Yarıçapa eşit bir nokta olursa onu da A kümesine(iç küme) yerleştiriyoruz

                A.append((x, y))
            else:
                B.append((x, y))

                # Kendi olusturdugumuz kurala göre (merkeze olan uzaklıkları) mesafeleri, yarıcapın icinde ve dısında bulunmalarına göre sınıflandırıyoruz
                # Yani, merkez değeri: C, yarıcap R, içte kalan(iç küme) degerler A kümesi, dışta kalan(dış küme) değerler B kümesidir

    return A, B, tuple(merkez), R


# GRAFIK CIZIMI

def grafik_ciz(veri, A, B, C, R):
    fig, ax = plt.subplots(figsize=(8, 8))
    ax.set_aspect('equal')

    A = np.array(A)
    B = np.array(B)

    np.array(veri)

    # "matplotlib" ile 8x8 lik bir çizim alanı ve eksen olusturuyoruz, A ve B'yi listeler halinde cagırıyoruz

    if len(A) > 0:
        ax.scatter(A[:, 0], A[:, 1], color = "green", label = "İç küme (A)", s  = 60)

    if len(B) > 0:
        ax.scatter(B[:, 0], B[:, 1], color="red", label="Dış küme (B)", s=60)

        # "len" fonksiyonuyla A veya B kümesinde değerlerin olup olmadığı kontrol edildikten sonra,
        # x ve ye degerleri icin nokta grafigini cizdik

    ax.scatter(C[0], C[1], color = "black", marker = "x", s = 100, label = "Merkez (C)")

    circle = plt.Circle((C[0], C[1]), R, color = "blue", fill=False, linestyle="--", linewidth=2)

    # Cemberimizin merkez noktası "C" etrafında bir daire olusturduktan sonra,
    # onu eksene ekliyoruz(ax.add_artist(circle))

    ax.add_artist(circle)

    plt.title(f"Dairesel Karar Kuralı\nMerkez: {C}, Yarıçap: {round(R, 2)}")
    plt.xlabel("X ekseni")
    plt.ylabel("Y ekseni")
    plt.grid(True)
    plt.legend()
    plt.show()

    # Eksenlerin, koordinatların etiketlerini ve isimlendirmelerini yapıyoruz


veri = [(1,2),(2,3),(5,4),(6,1),(3,5),(7,2)]
A, B, C, R = dairesel_ayirma(veri)

print("İç küme değerleri:", A)
print("Dış küme değerleri:", B)


grafik_ciz(veri, A, B, C, R)
