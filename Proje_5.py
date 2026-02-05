import random
import math
import time
import matplotlib.pyplot as plt
import numpy as np


class NQueensSolver:
    def __init__(self, n=16):
        self.n = n

    def get_heuristic(self, board):
        """
        Tahtadaki toplam tehdit (çakışma) sayısını hesaplar.
        Hedef bu sayıyı 0 yapmaktır.
        """
        conflicts = 0
        for i in range(self.n):
            for j in range(i + 1, self.n):
                # Aynı satır kontrolü (Sütunlar zaten farklı indislerde)
                if board[i] == board[j]:
                    conflicts += 1
                # Çapraz kontrolü (Diagonal)
                elif abs(board[i] - board[j]) == abs(i - j):
                    conflicts += 1
        return conflicts

    def get_random_board(self):
        """Her sütuna rastgele bir satır atayarak başlangıç durumu oluşturur."""
        return [random.randint(0, self.n - 1) for _ in range(self.n)]

    def solve_hill_climbing(self, max_restarts=1000):
        """
        Rastgele Yeniden Başlatmalı Tepe Tırmanma (Hill Climbing) Algoritması
        """
        print(f"\n--- {self.n} Vezir: Tepe Tırmanma (Hill Climbing) Başlıyor ---")
        start_time = time.time()

        for restart in range(max_restarts):
            current_board = self.get_random_board()
            current_h = self.get_heuristic(current_board)

            while True:
                if current_h == 0:
                    duration = time.time() - start_time
                    print(f"Çözüm bulundu! (Yeniden başlatma sayısı: {restart})")
                    print(f"Süre: {duration:.4f} saniye")
                    return current_board

                # Komşular arasında en iyisini bul (Steepest Ascent)
                best_neighbor = None
                best_neighbor_h = current_h

                # Tüm olası tek hamlelik komşuları tara
                # İyileştirme yapıp yapmadığına bak
                found_better = False
                for col in range(self.n):
                    original_row = current_board[col]
                    for row in range(self.n):
                        if row == original_row:
                            continue

                        current_board[col] = row
                        new_h = self.get_heuristic(current_board)

                        if new_h < best_neighbor_h:
                            best_neighbor_h = new_h
                            best_neighbor = list(current_board)
                            found_better = True

                        # Geri al (Backtrack)
                        current_board[col] = original_row

                if not found_better:
                    # Yerel minimuma takıldık, döngüyü kır ve restart at
                    break

                current_board = best_neighbor
                current_h = best_neighbor_h

        return None

    def solve_simulated_annealing(self, initial_temp=1000, cooling_rate=0.995):
        """
        Benzetimli Tavlama (Simulated Annealing) Algoritması
        """
        print(f"\n--- {self.n} Vezir: Benzetimli Tavlama (Simulated Annealing) Başlıyor ---")
        start_time = time.time()

        current_board = self.get_random_board()
        current_h = self.get_heuristic(current_board)
        temperature = initial_temp

        step = 0
        while temperature > 0.1:
            if current_h == 0:
                duration = time.time() - start_time
                print(f"Çözüm bulundu! (Adım sayısı: {step})")
                print(f"Süre: {duration:.4f} saniye")
                return current_board

            # Rastgele bir komşu seç
            col = random.randint(0, self.n - 1)
            row = random.randint(0, self.n - 1)
            neighbor_board = list(current_board)
            neighbor_board[col] = row

            neighbor_h = self.get_heuristic(neighbor_board)
            delta_e = neighbor_h - current_h

            # Eğer komşu daha iyiyse (delta_e < 0) veya
            # belirli bir olasılıkla (e^(-delta/T)) kabul et
            if delta_e < 0 or random.random() < math.exp(-delta_e / temperature):
                current_board = neighbor_board
                current_h = neighbor_h

            temperature *= cooling_rate
            step += 1

        # Eğer soğuma bitti ve çözüm bulunamadıysa Hill Climbing ile devam edilebilir
        # Ancak ödev kapsamında buraya kadar gelmesi beklenir.
        print("Sıcaklık limitine ulaşıldı, tam çözüm bulunamadı.")
        return current_board

    def visualize_board(self, board, title="Çözüm"):
        """Matplotlib ile tahtayı çizer."""
        board_grid = np.zeros((self.n, self.n))

        # Satranç tahtası deseni (0 ve 1)
        for r in range(self.n):
            for c in range(self.n):
                if (r + c) % 2 == 0:
                    board_grid[r, c] = 1

        fig, ax = plt.subplots(figsize=(8, 8))
        ax.imshow(board_grid, cmap='binary', extent=[0, self.n, 0, self.n])

        # Vezirleri yerleştir
        for col, row in enumerate(board):
            # Matplotlib koordinat sisteminde (x, y) -> (sütun, satır)
            # Görselde satırlar aşağıdan yukarı mı yukarıdan aşağı mı dikkat edilmeli
            # imshow default olarak (0,0)'ı sol üst alır, biz extent ile ayarladık.
            # Vezir simgesi '♛' veya 'Q'
            ax.text(col + 0.5, self.n - row - 0.5, '♛',
                    fontsize=20, ha='center', va='center', color='red')

        ax.set_xticks(np.arange(self.n))
        ax.set_yticks(np.arange(self.n))
        ax.set_xticklabels(np.arange(self.n))
        ax.set_yticklabels(np.arange(self.n)[::-1])  # Y eksenini ters çevir
        ax.grid(False)
        ax.set_title(title)
        plt.show()


if __name__ == "__main__":
    solver = NQueensSolver(n=16)

    # 1. Yöntem: Hill Climbing
    solution_hc = solver.solve_hill_climbing()
    if solution_hc:
        print("Hill Climbing Çözüm Dizisi:", solution_hc)
        solver.visualize_board(solution_hc, title="16 Vezir - Hill Climbing Çözümü")

    # 2. Yöntem: Simulated Annealing
    solution_sa = solver.solve_simulated_annealing()
    if solution_sa and solver.get_heuristic(solution_sa) == 0:
        print("Simulated Annealing Çözüm Dizisi:", solution_sa)
        # İkinci görseli de çizdirebiliriz, örnek olarak sadece HC görseli rapora konulabilir.
    else:
        print("Simulated Annealing optimum çözüme ulaşamadı, en iyi durum maliyeti:", solver.get_heuristic(solution_sa))