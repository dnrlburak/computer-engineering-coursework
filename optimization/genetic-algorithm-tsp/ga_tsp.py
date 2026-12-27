import numpy as np
import matplotlib.pyplot as plt
import random

# Problem Parametreleri
NUM_CITIES = 10          # Şehir sayısı
POPULATION_SIZE = 100    # Popülasyon boyutu
GENERATIONS = 500        # Maksimum jenerasyon sayısı
MUTATION_RATE = 0.1      # Mutasyon oranı
CROSSOVER_RATE = 0.8     # Çaprazlama oranı

# Sabit şehir koordinatları
def fixed_cities():
    # Şehirlerin sabit koordinatlarını döndürür
    return np.array([
        [0, 0], [10, 0], [10, 10], [0, 10], [5, 5],
        [7, 2], [2, 7], [6, 6], [3, 3], [8, 8]
    ])

cities = fixed_cities()

def calculate_distance(route):
    """
    Rota üzerindeki toplam uzaklığı hesaplar.
    Rota şehir 0'dan başlar ve 0'a geri döner.
    """
    distance = 0
    full_route = [0] + route + [0]  # Başlangıç ve bitış noktaları şehir 0
    for i in range(len(full_route) - 1):
        city1 = cities[full_route[i]]
        city2 = cities[full_route[i + 1]]
        distance += np.linalg.norm(city1 - city2)  # İki şehir arasındaki uzaklığı ekler
    return distance

def initialize_population():
    """
    Rastgele bireylerden oluşan başlangıç popülasyonu oluşturur.
    Her birey bir rota temsil eder (0 şehri hariç).
    """
    population = []
    for _ in range(POPULATION_SIZE):
        route = np.random.permutation(range(1, NUM_CITIES))  # Şehir 0 sabit, geri kalanlar rastgele
        population.append(route.tolist())
    return population

def selection(population, fitness):
    """
    Turnuva seçimi yöntemi kullanarak en iyi bireyleri seçer.
    Daha iyi uygunluğa (fitness) sahip bireyler seçilir.
    """
    selected = []
    for _ in range(len(population)):
        i, j = random.sample(range(len(population)), 2)  # Rastgele iki birey seç
        selected.append(population[i] if fitness[i] < fitness[j] else population[j])  # Daha iyisini ekle
    return selected

def crossover(parent1, parent2):
    """
    PMX benzeri çaprazlama yöntemi kullanarak iki ebeveynden çocuk birey oluşturur.
    CROSSOVER_RATE oranına bağlı olarak uygulanır.
    """
    if random.random() < CROSSOVER_RATE:  # Çaprazlama oranı kontrolü
        size = len(parent1)
        start, end = sorted(random.sample(range(size), 2))  # Rastgele bir aralık seç
        child = [-1] * size
        child[start:end + 1] = parent1[start:end + 1]  # Ebeveyn 1'den bir parça al
        for i in range(size):
            if parent2[i] not in child:  # Ebeveyn 2'den eksik genleri tamamla
                for j in range(size):
                    if child[j] == -1:
                        child[j] = parent2[i]
                        break
        return child
    else:
        return parent1.copy()  # Çaprazlama yapılmazsa ebeveyni aynen döndür

def mutate(route):
    """
    Rastgele iki şehir arasında yer değiştirerek mutasyon uygular.
    Mutasyon oranına (MUTATION_RATE) bağlı olarak uygulanır.
    """
    if random.random() < MUTATION_RATE:  # Mutasyon oranını kontrol et
        i, j = random.sample(range(len(route)), 2)
        route[i], route[j] = route[j], route[i]  # Rastgele iki geni yer değiştir

def ga():
    """
    Genetik Algoritma ile TSP çözümü.
    En iyi bireyi (elitizm) koruyarak popülasyonu geliştirir.
    """
    population = initialize_population()  # Başlangıç popülasyonu
    best_route = None
    best_distance = float('inf')  # En iyi mesafe başlangıçta sonsuz olarak ayarlanır
    history = []

    for generation in range(GENERATIONS):
        # Her bireyin uygunluğunu hesapla
        fitness = [calculate_distance(route) for route in population]
        current_best_index = np.argmin(fitness)  # En iyi bireyin indeksini bul
        current_best = fitness[current_best_index]

        # En iyi bireyi güncelle
        if current_best < best_distance:
            best_distance = current_best
            best_route = population[current_best_index]

        history.append(best_distance)  # Tarihçeye en iyi mesafeyi ekle

        # Elit bireyi koru (en iyi bireyi yeni popülasyona ekle)
        new_population = [population[current_best_index]]

        # Yeni popülasyon oluştur (seçim, çaprazlama, mutasyon)
        selected = selection(population, fitness)
        for i in range(0, len(selected) - 1, 2):  # Çiftler halinde ebeveyn seç
            parent1, parent2 = selected[i], selected[i + 1]
            child1 = crossover(parent1, parent2)
            child2 = crossover(parent2, parent1)
            mutate(child1)
            mutate(child2)
            new_population.extend([child1, child2])

        population = new_population[:POPULATION_SIZE]  # Popülasyon boyutunu koru

    # Sonuçları yazdır
    print("\n--- Sonuçlar ---")
    print(f"En iyi çözüm mesafesi: {best_distance:.6f}")
    print("En iyi rota sırası (0 ile başlayıp biten):", [0] + best_route + [0])

    return best_route, best_distance, history

# GA'yı çalıştır
best_route, best_distance, history = ga()

# Sonuçları Görselleştir
plt.figure(figsize=(10, 6))
plt.plot(history)  # Konverjans grafiği
plt.axhline(y=min(history), color='r', linestyle='--', label=f"Min Distance: {min(history):.6f}")
plt.xlabel('Generation')
plt.ylabel('Best Distance')
plt.title('GA TSP Convergence')
plt.legend()
plt.show()

# En iyi rotayı çiz
plt.figure(figsize=(8, 8))
full_route = [0] + best_route + [0]  # En iyi rota
for i in range(len(full_route) - 1):
    city1 = cities[full_route[i]]
    city2 = cities[full_route[i + 1]]
    plt.plot([city1[0], city2[0]], [city1[1], city2[1]], 'b-o')
plt.title(f'Best Route (Distance: {best_distance:.6f})')
plt.xlabel('X Coordinate')
plt.ylabel('Y Coordinate')
plt.show()
