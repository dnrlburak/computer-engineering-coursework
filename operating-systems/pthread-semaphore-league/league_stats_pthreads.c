#include <stdio.h>
#include <stdlib.h>
#include <pthread.h>
#include <semaphore.h>
#include <unistd.h>
#include <string.h>

/* * Takim verilerini tutan struct yapisi.
 * Istatistikler ve hesaplanan puanlar burada.
 */
typedef struct
{
    int galibiyet;
    int beraberlik;
    int maglubiyet;
    int atilan;
    int yenen;
    int puan;
    int averaj;
    char isim[60]; // Ismi sona aldik
} TakimVerisi;

// Global degiskenler
int max_puan = -1;
int min_puan = 9999;

// Kritik bolge icin semafor
sem_t mutex;

// Thread fonksiyonu
void* puan_hesapla(void* arg)
{
    TakimVerisi* t = (TakimVerisi*)arg;

    // 3 puan galibiyet, 1 puan beraberlik
    t->puan = (t->galibiyet * 3) + t->beraberlik;
    t->averaj = t->atilan - t->yenen;

    // Semafor ile min/max guncelleme
    sem_wait(&mutex);
   
    if (t->puan > max_puan)
    {
        max_puan = t->puan;
    }
   
    if (t->puan < min_puan)
    {
        min_puan = t->puan;
    }
   
    sem_post(&mutex);

    pthread_exit(NULL);
}

// Qsort icin karsilastirma fonksiyonu
// Puan -> Averaj -> Atilan Gol
int sirala(const void* a, const void* b)
{
    TakimVerisi* t1 = (TakimVerisi*)a;
    TakimVerisi* t2 = (TakimVerisi*)b;

    // Puan farki
    if (t1->puan != t2->puan)
        return t2->puan - t1->puan; // Buyukten kucuge
       
    // Averaj farki
    if (t1->averaj != t2->averaj)
        return t2->averaj - t1->averaj;

    // Atilan gol farki
    return t2->atilan - t1->atilan;
}

int main()
{
    int n, q_limit, r_limit;

    // Giris okuma (input redirection ile calisacak)
    if (scanf("%d", &n) != 1) return 0;
    scanf("%d", &q_limit);
    scanf("%d", &r_limit);

    // Bellek ayirma
    TakimVerisi* lig = (TakimVerisi*)malloc(sizeof(TakimVerisi) * n);
    pthread_t* tid = (pthread_t*)malloc(sizeof(pthread_t) * n);

    // Semaforu 1 degeriyle baslat
    sem_init(&mutex, 0, 1);

    int i;
    for (i = 0; i < n; i++)
    {
        // Verileri struct icine oku
        scanf("%s %d %d %d %d %d",
              lig[i].isim,
              &lig[i].galibiyet,
              &lig[i].beraberlik,
              &lig[i].maglubiyet,
              &lig[i].atilan,
              &lig[i].yenen);

        // Thread olustur
        if (pthread_create(&tid[i], NULL, puan_hesapla, (void*)&lig[i]) != 0)
        {
            perror("Thread hatasi");
            free(lig);
            free(tid);
            return 1;
        }
    }

    // Threadleri bekle
    for (i = 0; i < n; i++)
    {
        pthread_join(tid[i], NULL);
    }

    sem_destroy(&mutex);

    // Siralama yap
    qsort(lig, n, sizeof(TakimVerisi), sirala);

    // Sonuclari yazdir
    for (i = 0; i < n; i++)
    {
        printf("%s %d", lig[i].isim, lig[i].puan);

        if (i < q_limit)
        {
            printf(" - Qualified");
        }
        else if (i >= n - r_limit)
        {
            printf(" - Relegated");
        }
       
        printf("\n");
    }

    printf("\nHighest point: %d\n", max_puan);
    printf("Lowest point: %d\n", min_puan);

    // Temizlik
    free(lig);
    free(tid);

    return 0;
}
