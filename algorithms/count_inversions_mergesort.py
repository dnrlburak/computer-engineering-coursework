toplam_terslik= 0
def terslik_sayma(dizi):
    global toplam_terslik 
    toplam_terslik=0
    merge_sort(dizi)
    return toplam_terslik
    
def merge_sort(dizi):
    global toplam_terslik
    
    if len(dizi)<=1:
        return dizi
        
    orta = len(dizi)//2
    
    sol_taraf= merge_sort(dizi[:orta])
    sag_taraf= merge_sort(dizi[orta:])
    
    sirali_dizi=[]
    i=0
    j=0
    
    while i<len(sol_taraf) and j<len(sag_taraf):
        if sol_taraf[i] <= sag_taraf[j]:
            sirali_dizi.append(sol_taraf[i])
            i+=1
        else:
            sirali_dizi.append(sag_taraf[j])
            j+=1
            toplam_terslik += (len(sol_taraf)-i)
            
    sirali_dizi.extend(sol_taraf[i:])#geri kalan varsa eğer while döngüsünde and ile bakıldığı için kalan olabilir.
    sirali_dizi.extend(sag_taraf[j:])
    
    
    
    return sirali_dizi