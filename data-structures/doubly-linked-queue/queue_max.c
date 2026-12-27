#include <stdio.h>
#include <stdlib.h>
struct node{
    int data;
    struct node *next;
    struct node *prev;
    int index;
};
struct queue{
    struct node *front;
    struct node *rear;
};


struct queue *q;
void create_queue(struct queue *);
struct queue *insert(struct queue *,int,int);
struct queue *delete_element(struct queue *);
struct queue *findMAX(struct queue *,int);



int main() {
               
                int i=1;
                int val=0;
                 q = (struct queue *)malloc(sizeof(struct queue));
                create_queue(q);
                while(1){
                
                scanf("%d", &val);
                    if(val==-1){
                        break;
                    }
                q = insert(q,val,i);
                i= i+1;
                }
                
                int step=0;
                scanf("%d",&step);
                q = findMAX(q,step);
                
               

}

void create_queue(struct queue *q)
{
    q -> rear = NULL;
    q -> front = NULL;
}


struct queue *insert(struct queue *q,int val,int indexx){
    struct node *ptr;
    ptr = (struct node*)malloc(sizeof(struct node));
    ptr -> data = val;
    ptr -> index = indexx;
    ptr->next = NULL;
    ptr->prev = NULL;
    if(q -> front == NULL)
    {
        q -> front = ptr;
        q -> rear = ptr;
    }
    else
    {
        q->rear->next = ptr; 
        ptr->prev = q->rear; 
        q->rear = ptr; 
    }
    return q;
}





struct queue *delete_element(struct queue *q) {
    if (q->front == NULL) {
        printf("\nUNDERFLOW: Queue is empty.\n");
        return q;
    }
    struct node *ptr = q->front;
    printf("\nThe value being deleted is: %d (Index: %d)", ptr->data, ptr->index);

    q->front = q->front->next;

    if (q->front != NULL) {
        q->front->prev = NULL;
    }
    else {
        q->rear = NULL; 
    }

    free(ptr); 
    return q;
}

struct queue *findMAX(struct queue *q,int steps){
    struct node *ptrF,*ptrR;
    ptrF = q -> front;
    ptrR = q -> rear;
    int secilenler[steps];
    int secilenindexler[steps];
    int toplam=0;
    for(int i=0;i<steps;i++){
        if(ptrR->data > ptrF->data){
            toplam+=ptrR->data;
            secilenler[i]=ptrR->data;
            secilenindexler[i]=ptrR->index;
         
        }
        else {
            toplam+=ptrF->data;
            secilenler[i]=ptrF->data;
            secilenindexler[i]=ptrF->index;
                        
            
        }

            ptrR= ptrR->prev;
            ptrF= ptrF->next;
    }

    printf("%d\n",toplam);
    for(int j=0; j<steps; j++){
    printf("%d %d\n",secilenler[j], secilenindexler[j]);
    }
    return q;    
}
















