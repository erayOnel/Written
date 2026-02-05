import matplotlib.pyplot as plt
import numpy as np


turkey_cities_info = {
    'Adana': (37.0, 35.3213), 'Adıyaman': (37.7648, 38.2786), 'Afyonkarahisar': (38.7638, 30.5403),
    'Ağrı': (39.7217, 43.0567), 'Amasya': (40.65, 35.8333), 'Ankara': (39.9334, 32.8597),
    'Antalya': (36.8969, 30.7133), 'Artvin': (41.1811, 41.8206), 'Aydın': (37.8481, 27.8453),
    'Balıkesir': (39.6484, 27.8826), 'Bilecik': (40.1506, 29.98), 'Bingöl': (38.8847, 40.5019),
    'Bitlis': (38.4, 42.1167), 'Bolu': (40.7333, 31.6), 'Burdur': (37.7167, 30.2833),
    'Bursa': (40.1885, 29.0610), 'Çanakkale': (40.1553, 26.4142), 'Çankırı': (40.6, 33.6167),
    'Çorum': (40.5506, 34.9556), 'Denizli': (37.7765, 29.0864), 'Diyarbakır': (37.9100, 40.2300),
    'Edirne': (41.6667, 26.5667), 'Elazığ': (38.6667, 39.2167), 'Erzincan': (39.75, 39.5),
    'Erzurum': (39.9000, 41.2700), 'Eskişehir': (39.7767, 30.5206), 'Gaziantep': (37.0667, 37.3833),
    'Giresun': (40.9167, 38.4), 'Gümüşhane': (40.4667, 39.4833), 'Hakkari': (37.5833, 43.7333),
    'Hatay': (36.4018, 36.3498), 'Isparta': (37.7667, 30.55), 'Mersin': (36.8, 34.6333),
    'İstanbul': (41.0082, 28.9784), 'İzmir': (38.4237, 27.1428), 'Kars': (40.6167, 43.1),
    'Kastamonu': (41.3767, 33.7764), 'Kayseri': (38.7333, 35.4833), 'Kırklareli': (41.7333, 27.2253),
    'Kırşehir': (39.15, 34.1667), 'Kocaeli': (40.7667, 29.9167), 'Konya': (37.8667, 32.4833),
    'Kütahya': (39.4167, 29.9833), 'Malatya': (38.35, 38.3167), 'Manisa': (38.6191, 27.4289),
    'Kahramanmaraş': (37.5833, 36.9333), 'Mardin': (37.3167, 40.7333), 'Muğla': (37.2167, 28.3667),
    'Muş': (38.7333, 41.4911), 'Nevşehir': (38.6267, 34.7122), 'Niğde': (37.9667, 34.6833),
    'Ordu': (40.9833, 37.8833), 'Rize': (41.0208, 40.5219), 'Sakarya': (40.7833, 30.4),
    'Samsun': (41.2867, 36.3300), 'Siirt': (37.9333, 41.95), 'Sinop': (42.0231, 35.1531),
    'Sivas': (39.75, 37.0167), 'Tekirdağ': (40.9833, 27.5167), 'Tokat': (40.3167, 36.55),
    'Trabzon': (41.0015, 39.7178), 'Tunceli': (39.1072, 39.5481), 'Şanlıurfa': (37.1500, 38.8000),
    'Uşak': (38.6833, 29.4), 'Van': (38.4942, 43.3800), 'Yozgat': (39.82, 34.8044),
    'Zonguldak': (41.4564, 31.7987), 'Aksaray': (38.3686, 34.0303), 'Bayburt': (40.2552, 40.2249),
    'Karaman': (37.1833, 33.2167), 'Kırıkkale': (39.8468, 33.5153), 'Batman': (37.8833, 41.1333),
    'Şırnak': (37.5167, 42.4667), 'Bartın': (41.6344, 32.3375), 'Ardahan': (41.1109, 42.7022),
    'Iğdır': (39.9167, 44.0333), 'Yalova': (40.65, 29.2667), 'Karabük': (41.2, 32.6333),
    'Kilis': (36.7167, 37.1167), 'Osmaniye': (37.0742, 36.2478), 'Düzce': (40.8439, 31.1569)
}
# Her ilin koordinatlarını(enlem, boylamlarını) listeliyoruz.


turkey_neighbors = {
    'Adana': ['Mersin', 'Niğde', 'Kayseri', 'Osmaniye', 'Hatay'],
    'Adıyaman': ['Malatya', 'Diyarbakır', 'Şanlıurfa', 'Gaziantep'],
    'Afyonkarahisar': ['Kütahya', 'Uşak', 'Denizli', 'Burdur', 'Isparta', 'Konya', 'Eskişehir'],
    'Ağrı': ['Iğdır', 'Kars', 'Erzurum', 'Muş', 'Bitlis', 'Van'],
    'Amasya': ['Samsun', 'Tokat', 'Yozgat', 'Çorum'],
    'Ankara': ['Kırıkkale', 'Kırşehir', 'Aksaray', 'Konya', 'Eskişehir', 'Bolu', 'Çankırı'],
    'Antalya': ['Muğla', 'Burdur', 'Isparta', 'Karaman', 'Mersin'],
    'Artvin': ['Rize', 'Erzurum', 'Ardahan'],
    'Aydın': ['İzmir', 'Manisa', 'Denizli', 'Muğla'],
    'Balıkesir': ['Çanakkale', 'İzmir', 'Manisa', 'Kütahya', 'Bursa'],
    'Bilecik': ['Bursa', 'Kütahya', 'Eskişehir', 'Sakarya', 'Bolu'],
    'Bingöl': ['Muş', 'Erzurum', 'Erzincan', 'Tunceli', 'Diyarbakır'],
    'Bitlis': ['Van', 'Siirt', 'Batman', 'Muş', 'Ağrı'],
    'Bolu': ['Düzce', 'Zonguldak', 'Karabük', 'Çankırı', 'Ankara', 'Eskişehir', 'Bilecik', 'Sakarya'],
    'Burdur': ['Antalya', 'Isparta', 'Afyonkarahisar', 'Denizli', 'Muğla'],
    'Bursa': ['Balıkesir', 'Kütahya', 'Bilecik', 'Sakarya', 'Kocaeli', 'Yalova'],
    'Çanakkale': ['Balıkesir', 'Tekirdağ'],
    'Çankırı': ['Kastamonu', 'Karabük', 'Bolu', 'Ankara', 'Kırıkkale', 'Çorum'],
    'Çorum': ['Sinop', 'Kastamonu', 'Çankırı', 'Yozgat', 'Amasya', 'Samsun'],
    'Denizli': ['Muğla', 'Burdur', 'Afyonkarahisar', 'Uşak', 'Manisa', 'Aydın'],
    'Diyarbakır': ['Batman', 'Muş', 'Bingöl', 'Elazığ', 'Malatya', 'Adıyaman', 'Şanlıurfa', 'Mardin'],
    'Edirne': ['Tekirdağ', 'Kırklareli'],
    'Elazığ': ['Tunceli', 'Bingöl', 'Diyarbakır', 'Malatya', 'Adıyaman'],
    'Erzincan': ['Giresun', 'Gümüşhane', 'Bayburt', 'Erzurum', 'Bingöl', 'Tunceli'],
    'Erzurum': ['Artvin', 'Ardahan', 'Kars', 'Ağrı', 'Muş', 'Bingöl', 'Erzincan', 'Bayburt'],
    'Eskişehir': ['Kütahya', 'Afyonkarahisar', 'Konya', 'Ankara', 'Bolu', 'Bilecik'],
    'Gaziantep': ['Adıyaman', 'Şanlıurfa', 'Kilis', 'Hatay', 'Osmaniye', 'Kahramanmaraş'],
    'Giresun': ['Trabzon', 'Gümüşhane', 'Erzincan', 'Sivas', 'Ordu'],
    'Gümüşhane': ['Trabzon', 'Bayburt', 'Erzincan', 'Giresun'],
    'Hakkari': ['Van', 'Şırnak'],
    'Hatay': ['Adana', 'Osmaniye', 'Gaziantep'],
    'Isparta': ['Antalya', 'Burdur', 'Afyonkarahisar', 'Konya'],
    'Mersin': ['Antalya', 'Karaman', 'Konya', 'Niğde', 'Adana'],
    'İstanbul': ['Tekirdağ', 'Kocaeli'],
    'İzmir': ['Balıkesir', 'Manisa', 'Aydın'],
    'Niğde': ['Adana', 'Mersin', 'Konya', 'Aksaray', 'Nevşehir', 'Kayseri'],
    'Kayseri': ['Sivas', 'Yozgat', 'Nevşehir', 'Niğde', 'Adana', 'Kahramanmaraş'],
    'Kocaeli': ['İstanbul', 'Yalova', 'Bursa', 'Sakarya'],
    'Yalova': ['İstanbul', 'Kocaeli', 'Bursa'],
    'Tekirdağ': ['İstanbul', 'Kırklareli', 'Edirne', 'Çanakkale'],
    'Kırklareli': ['Tekirdağ', 'Edirne'],
    'Sakarya': ['Kocaeli', 'Bilecik', 'Bolu', 'Düzce'],
    'Düzce': ['Sakarya', 'Bolu', 'Zonguldak'],
    'Zonguldak': ['Düzce', 'Bolu', 'Karabük', 'Bartın'],
    'Karabük': ['Zonguldak', 'Bolu', 'Çankırı', 'Kastamonu'],
    'Kastamonu': ['Karabük', 'Çankırı', 'Sinop', 'Bartın'],
    'Sinop': ['Kastamonu', 'Çorum', 'Samsun'],
    'Samsun': ['Sinop', 'Çorum', 'Amasya', 'Tokat', 'Ordu'],
    'Ordu': ['Samsun', 'Tokat', 'Sivas', 'Giresun'],
    'Tokat': ['Samsun', 'Amasya', 'Yozgat', 'Sivas', 'Ordu'],
    'Yozgat': ['Çorum', 'Amasya', 'Tokat', 'Sivas', 'Kayseri', 'Nevşehir', 'Kırşehir'],
    'Kırşehir': ['Yozgat', 'Nevşehir', 'Aksaray', 'Ankara', 'Kırıkkale'],
    'Kırıkkale': ['Ankara', 'Kırşehir', 'Yozgat', 'Çorum', 'Çankırı'],
    'Aksaray': ['Ankara', 'Kırşehir', 'Nevşehir', 'Niğde', 'Konya'],
    'Nevşehir': ['Kırşehir', 'Yozgat', 'Kayseri', 'Niğde', 'Aksaray'],
    'Konya': ['Ankara', 'Aksaray', 'Niğde', 'Karaman', 'Mersin', 'Antalya', 'Isparta', 'Afyonkarahisar', 'Eskişehir'],
    'Karaman': ['Konya', 'Mersin', 'Antalya'],
    'Osmaniye': ['Adana', 'Hatay', 'Gaziantep', 'Kahramanmaraş'],
    'Kahramanmaraş': ['Osmaniye', 'Gaziantep', 'Adıyaman', 'Malatya', 'Sivas', 'Kayseri'],
    'Malatya': ['Kahramanmaraş', 'Adıyaman', 'Diyarbakır', 'Elazığ', 'Sivas'],
    'Sivas': ['Malatya', 'Kahramanmaraş', 'Kayseri', 'Yozgat', 'Tokat', 'Ordu', 'Giresun', 'Erzincan'],
    'Tunceli': ['Elazığ', 'Bingöl', 'Erzincan'],
    'Bayburt': ['Erzincan', 'Erzurum', 'Gümüşhane'],
    'Ardahan': ['Erzurum', 'Kars', 'Artvin'],
    'Kars': ['Ardahan', 'Erzurum', 'Ağrı', 'Iğdır'],
    'Iğdır': ['Kars', 'Ağrı'],
    'Muş': ['Ağrı', 'Bitlis', 'Bingöl', 'Diyarbakır', 'Erzurum'],
    'Batman': ['Bitlis', 'Muş', 'Diyarbakır', 'Siirt'],
    'Siirt': ['Bitlis', 'Batman', 'Diyarbakır', 'Şırnak', 'Van'],
    'Van': ['Ağrı', 'Bitlis', 'Siirt', 'Hakkari', 'Şırnak'],
    'Şırnak': ['Van', 'Siirt', 'Hakkari'],
    'Şanlıurfa': ['Adıyaman', 'Diyarbakır', 'Mardin', 'Gaziantep'],
    'Mardin': ['Diyarbakır', 'Şanlıurfa', 'Batman', 'Siirt'],
    'Kilis': ['Gaziantep'],
    'Bartın': ['Zonguldak', 'Kastamonu'],
    'Rize': ['Artvin', 'Trabzon'],
    'Trabzon': ['Rize', 'Giresun', 'Gümüşhane'],
    'Uşak': ['Afyonkarahisar', 'Kütahya', 'Manisa', 'Denizli'],
    'Manisa': ['İzmir', 'Aydın', 'Denizli', 'Uşak', 'Kütahya', 'Balıkesir'],
    'Kütahya': ['Manisa', 'Uşak', 'Afyonkarahisar', 'Eskişehir', 'Bilecik', 'Bursa', 'Balıkesir']
}
# Burada da her şehrin komşu şehirlerini listeliyoruz


def four_color_map(graph):

    colors = {}
    available_colors = [1, 2, 3, 4]
    # Hangi şehrin hangi renge sahip olacağını "colors" sozlugu icerisine yazıcaz
    # Farklı renkleri de sayılarla ifade edicez: 1, 2, 3, 4

    complete_graph = graph.copy()
    all_cities = set()
    for city, neighbors in graph.items():
        all_cities.add(city)
        all_cities.update(neighbors)

    for city in all_cities:
        if city not in complete_graph:
            complete_graph[city] = []
            # Eksik şehirleri tamamladıgımız kısım, algoritmanın renklendirme yaparken hata vermemesi icin önlem niteliginde bir kısım


    cities = sorted(complete_graph.keys(), key=lambda x: len(complete_graph[x]), reverse=True)
    # Komşusu fazla olan ülkeleri önce renklendirecek şekilde sıralıyoruz

    for city in cities:
        used_colors = set()
        for neighbor in complete_graph[city]:
            if neighbor in colors:
                used_colors.add(colors[neighbor])
                # "complete_graph" icindeki seçili şehirin komsularını tek tek onceden boyanmıs mı diye kontrol ediyoruz, öyle ise kullanılmıs renkler listesine o rengi(numarayı) ekleme yapıyoruz

        for color in available_colors:
            if color not in used_colors:
                colors[city] = color
                break
                # Boyalı olmayan şehri komşularındaki renkleri kontrol ettikten sonra boşta olan rengi atıyoruz
    return colors

def create_turkey_map():

    fig, ax = plt.subplots(1, 1, figsize=(16, 12))
    # "matplotlib" yardımıyla eksen olusturmaya baslıyoruz

    coloring = four_color_map(turkey_neighbors)
    color_palette = {1: 'red', 2: 'blue', 3: 'green', 4: 'orange'}
    # kullandıgımız numaraları renklere eşliyoruz

    for city, color_code in coloring.items():
        if city in turkey_cities_info:
            lat, lon = turkey_cities_info[city]
            color = color_palette[color_code]

            ax.plot(lon, lat, 'o', markersize=8, color=color, alpha=0.8)

            ax.text(lon, lat, city, fontsize=7, ha='center', va='bottom',
                    bbox=dict(boxstyle="round,pad=0.2", facecolor='white', alpha=0.7))
                    # Koordinatların bulundugu listedeki enlem, boylam degerleri ile figurumuzu ciziyoruz, her il icin haritada renkli bir nokta belirliyoruz, noktaların yanlarına isimlerini yazdırıyoruz


    for city, neighbors in turkey_neighbors.items():
        if city in turkey_cities_info:
            city_lat, city_lon = turkey_cities_info[city]
            for neighbor in neighbors:
                if neighbor in turkey_cities_info:
                    neighbor_lat, neighbor_lon = turkey_cities_info[neighbor]
                    ax.plot([city_lon, neighbor_lon], [city_lat, neighbor_lat],
                            'gray', linewidth=0.8, alpha=0.5)
                            # Her sehrin komsuları kontrol edilir, sehir ile komsular arasında gri bir cizgi ile baglantılar gosterilir

    # Harita ayarları
    ax.set_xlim(25, 45)
    ax.set_ylim(35, 43)
    ax.set_aspect('equal')
    ax.set_facecolor('#f5f5f5')
    ax.grid(True, alpha=0.3)
    # Haritayı enlem, boylam oranı bozulmayacak sekilde ayarlıyoruz, ızgara cizgilerini, ülke sınırlarını belirtiyoruz

    ax.set_title('Türkiye İlleri - Dört Renk Teoremi Uygulaması\n'
                 'Komşu İller Farklı Renklerde', fontsize=14, pad=20)

    plt.tight_layout()
    plt.show()

    # Sonuçları yazdır
    print("TÜRKİYE İLLERİ RENKLENDİRME SONUÇLARI")
    print("=" * 40)

    color_names = {1: "KIRMIZI", 2: "MAVİ", 3: "YEŞİL", 4: "TURUNCU"}

    for color_num in range(1, 5):
        cities_in_color = [city for city, color in coloring.items() if color == color_num]
        print(f"\n{color_names[color_num]} RENK ({len(cities_in_color)} il):")
        print(", ".join(sorted(cities_in_color)))

    print(f"\nTOPLAM: {len(coloring)} il başarıyla renklendirildi!")
    # Konsol kısmı için bilgilendirme yazılır, hangi renkle kac ilin boyandıgı, hangi illerin hangi renklerle boyandıgı


# Ana programı çalıştır
if __name__ == "__main__":
    print("Türkiye Haritası - Dört Renk Teoremi Uygulaması")
    create_turkey_map()
