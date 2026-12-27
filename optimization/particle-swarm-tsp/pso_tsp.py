import numpy as np
import matplotlib.pyplot as plt

# Problem Parametreleri
NUM_CITIES = 10          # Şehir sayısı
NUM_PARTICLES = 50       # Parçacık sayısı
MAX_ITER = 500           # Maksimum iterasyon sayısı
w = 0.5                  # Eylemsizlik ağırlığı
c1 = 1.5                 # Bireysel en iyi katsayısı
c2 = 1.5                 # Sürü en iyi katsayısı

# Sabit şehir koordinatları
def fixed_cities():
    return np.array([
        [0, 0], [10, 0], [10, 10], [0, 10], [5, 5],
        [7, 2], [2, 7], [6, 6], [3, 3], [8, 8]
    ])

cities = fixed_cities()

def calculate_distance(route):
    """Toplam uzaklığı hesaplar. Şehir 0'dan başlar ve döner."""
    distance = 0
    full_route = [0] + route.tolist() + [0]
    for i in range(len(full_route) - 1):
        city1 = cities[full_route[i]]
        city2 = cities[full_route[i + 1]]
        distance += np.linalg.norm(city1 - city2)
    return distance

def initialize_particles():
    """Parçacıkları rastgele başlatır, ancak şehir 0 sabit kalır."""
    particles = []
    for _ in range(NUM_PARTICLES):
        route = np.random.permutation(range(1, NUM_CITIES))  # Şehir 0 hariç
        particles.append(route)
    velocities = [np.zeros(NUM_CITIES - 1) for _ in range(NUM_PARTICLES)]
    return particles, velocities

# PSO Ana Fonksiyonu
def pso():
    particles, velocities = initialize_particles()
    p_best = particles.copy()
    p_best_scores = [calculate_distance(p) for p in particles]
    g_best = p_best[np.argmin(p_best_scores)]
    g_best_score = min(p_best_scores)

    history = []  # Konverjans takibi için

    for iteration in range(MAX_ITER):
        for i, particle in enumerate(particles):
            # Hızı güncelle
            r1, r2 = np.random.rand(), np.random.rand()
            velocities[i] = (w * velocities[i]
                             + c1 * r1 * (p_best[i] - particle)
                             + c2 * r2 * (g_best - particle))
           
            # Konumu (rota) güncelle (swap-based approach)
            swap_index = np.random.choice(NUM_CITIES - 1, size=2, replace=False)
            particle[swap_index[0]], particle[swap_index[1]] = particle[swap_index[1]], particle[swap_index[0]]

            # Yeni uzaklığı hesapla
            new_distance = calculate_distance(particle)

            # pBest ve gBest güncelle
            if new_distance < p_best_scores[i]:
                p_best[i] = particle.copy()
                p_best_scores[i] = new_distance
                if new_distance < g_best_score:
                    g_best = particle.copy()
                    g_best_score = new_distance

        history.append(g_best_score)
   
    print("\n--- Sonuçlar ---")
    print(f"En iyi çözüm mesafesi: {g_best_score:.2f}")
    print("En iyi rota sırası :", [0] + g_best.tolist() + [0])

    return g_best, g_best_score, history

# PSO'yu çalıştır
best_route, best_distance, history = pso()

# Sonuçları Görselleştir
plt.figure(figsize=(10, 6))
plt.plot(history)
plt.xlabel('Iteration')
plt.ylabel('Best Distance')
plt.title('PSO TSP Convergence')
plt.show()

# En iyi rotayı çiz
plt.figure(figsize=(8, 8))
full_route = [0] + best_route.tolist() + [0]
for i in range(len(full_route) - 1):
    city1 = cities[full_route[i]]
    city2 = cities[full_route[i + 1]]
    plt.plot([city1[0], city2[0]], [city1[1], city2[1]], 'b-o')
plt.title(f'Best Route (Distance: {best_distance:.2f})')
plt.xlabel('X Coordinate')
plt.ylabel('Y Coordinate')
plt.show()

