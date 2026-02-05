from collections import defaultdict

shape1 = {
    (0, 0), (0, 1), (0, 2), (0, 3),
    (1, 1), (1, 2), (1, 3),
    (2, 0), (2, 1), (2, 2), (2, 3),
}

shape2 = {
    (0, 0), (0, 1), (0, 2), (0, 3), (0, 4),
    (1, 1), (1, 2), (1, 3), (1, 4),
    (2, 0), (2, 1), (2, 2), (2, 3), (2, 4)
}

def create_grid(cells):
    neighbours = defaultdict(list)

    for row, column in sorted(cells):
        for move_row, move_column in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            current = (row, column)
            neighbour = (row + move_row, column + move_column)
            # (satır, sütun) formatında adımlarımızı tanımlıyoruz örneğin, (-1, 0) --> satırda bir üst kısma çıkmaktır.

            if neighbour in cells:
                neighbours[current].append(neighbour)
                # Aktif bulunduğumuz hücrenin(current) etrafındaki degerleri, şekilin içindeki koordinatlarla eşleşiyorsa yani şeklin dışına çıkmıyorsa "neighbours" listesine ekliyoruz.
                # Bütün hücreler için bu adımlar fonksiyonun içinde tekrarlanıyor

    return neighbours

def count_paths(cells, count_reverse_as_distinct=True):

    graph = create_grid(cells)
    size = len(cells)
    # Toplam hücre sayısını(size) bütün hücreleri ziyaret ettiğiimizi kontrol etmek için kullanıcaz
    all_cells = list(sorted(cells))
    # Şeklin içindeki bütün koordinatları(all_cells) ve her bir hücrenin komşularını(graph) tanımlıyoruz

    ends = [cell for cell in all_cells if len(graph[cell]) == 1]

    preferred_starts = ends if len(ends) in (0, 2) else all_cells

    visited = set()
    total = 0
    # Gezdiğimiz hücreler ve toplam değerlerini tanımlıyoruz

    def depth_first_search(current, used):
        nonlocal total
        if used == size:
            total += 1
            return
            # İlerlediğimiz adımların daha önceden gidilip gidilmediğini kontrol ediyor, buna göre toplama, ekleme yapıyoruz

        for neighbour in graph[current]:
            if neighbour in visited:
                continue
                # Eğer hücre ziyaret edildiyse atlıyoruz

            unused = sum((n not in visited) for n in graph[neighbour])
            if unused == 0 and used != size - 1:
                continue
                # Son"neighbour" değerinin kaç farklı komşusu var kontrol ediyor,
                # Eğer ziyaret etmek istediğimiz hücrenin komsusu yoksa veya toplam hücre sayısını doldurmayacak isek bu yolu eliyoruz

            visited.add(neighbour)
            depth_first_search(neighbour, used + 1)
            visited.remove(neighbour)
            # visited degerine komsu hucreyi önce ekleyip, adım atıyoruz ve sonrasında eklediğimiz hücreyi çıkarıyoruz


    for start in preferred_starts:
        visited.clear()
        visited.add(start)
        depth_first_search(start, 1)
        # Hamilton yolu icin her baslangıc yerine uç noktalardan başlıyoruz ve her aramada visited degerini temizliyoruz

    return total if count_reverse_as_distinct else total // 2
    # Toplam yol sayısını(geri dönüşleri toplama dahil edicek veya etmeyecek şekilde) döndürüyoruz

if __name__ == "__main__":
    shapes = [shape1, shape2]

    for index, shape in enumerate(shapes, start=1):
        total_paths = count_paths(shape, True)
        print(f"Total paths for shape {index}: {total_paths}")

