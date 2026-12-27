def element_bulma(arr1,arr2,k):
    len1 = len(arr1)
    len2 =len(arr2)
    
    if len1 == 0:
        return arr2[k-1]             #Liste 1in elemanları bitti diğerine geç
    if len2 == 0:
        return arr1[k-1]
    
    if k==1:
        return min(arr1[0], arr2[0]) #aranacak eleman 1 kaldığı için hangisi küçükse o
    mid1= min(len1, k//2)            #dizilerin dışına çıkmamak için min kullanıyoruz
    mid2= min(len2, k//2)
    
    val1=arr1[mid1-1]
    val2=arr2[mid2-1]
    
    if val1 < val2 :
        return element_bulma(arr1[mid1:],arr2, k-mid1)
    else:
         return element_bulma(arr1,arr2[mid2:], k-mid2)