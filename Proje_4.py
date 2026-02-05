import numpy as np
from collections import deque

n = 20
grid = np.zeros((n, n))
np.random.seed(1)

for z in range(100):
    grid[np.random.randint(0, n), np.random.randint(0, n)] = -1
grid[0, 0] = 0;
grid[n - 1, n - 1] = 0
# İlk ve son hanenin 0 oldugundan emin oluyoruz
# 20x20'lik bir matris olusturup 100 tane rastgele alan seciyoruz ve onları -1'e eşitliyoruz.


def move(queue, visited_own, visited_other):
    if not queue: return None

    current = queue.popleft()

    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        r, c = current[0] + dr, current[1] + dc

        if 0 <= r < n and 0 <= c < n and grid[r, c] != -1:
            # Yolun acık olup olmadıgını kontrol ediyoruz
            if (r, c) not in visited_own:
                visited_own[(r, c)] = current
                queue.append((r, c))
                # Ziyaret edilip edilmediğini kontrol ediyoruz

                if (r, c) in visited_other:
                    return (r, c)
                # Sondan ve bastan yollar birlestiyse bulusma noktasını not ediyoruz
    return None


def solve_maze_fixed():
    print("--- Analiz Başladı ---")
    start, visited_start = deque([(0, 0)]), {(0, 0): None}
    end, visited_end = deque([(n - 1, n - 1)]), {(n - 1, n - 1): None}
    # Baslangıc ve ana noktalarını belirliyoruz
    adim_sayaci = 0
    while start and end:
        adim_sayaci += 1

        # 1. HAMLE: Başlangıçtan İlerle
        # Kendi defteri: visited_start, Karşı defter: visited_end
        meet_node = move(start, visited_start, visited_end)
        if meet_node:
            print(f"Buluşma (Start hamlesinde) gerçekleşti! Toplam adım: {adim_sayaci}")
            return bridge(meet_node, visited_start, visited_end)

        # 2. HAMLE: Sondan İlerle (DÜZELTİLEN KISIM BURASI)
        # Kendi defteri: visited_end, Karşı defter: visited_start
        meet_node = move(end, visited_end, visited_start)  # BURASI DÜZELDİ
        if meet_node:
            print(f"Buluşma (End hamlesinde) gerçekleşti! Toplam adım: {adim_sayaci}")
            return bridge(meet_node, visited_start, visited_end)

    return "Yol yok"


def bridge(meet_node, v_start, v_end):
    path = []

    point = meet_node
    while point:
        path.append(point)
        point = v_start[point]
    path.reverse()

    point = v_end[meet_node]  # Buluşma noktasının ebeveyniyle başla
    while point:
        path.append(point)
        point = v_end[point]
    return path


sonuc = solve_maze_fixed()
print("\nBULUNAN YOL:")
print(sonuc)

