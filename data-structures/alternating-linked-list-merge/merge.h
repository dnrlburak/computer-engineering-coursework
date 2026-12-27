#ifndef MERGE_H
#define MERGE_H

#include <stdio.h>
#include <stdlib.h>

struct nodeFB {
    int id;
    int age;
    struct nodeFB *next;
};

struct nodeGS {
    int id;
    struct nodeGS *next;
};

struct newNodeFB {
    int id;
    int age;
    struct newNodeFB *next;
};

static inline void insertFB(struct nodeFB **head_ref, int id, int age) {
    struct nodeFB *new_node = (struct nodeFB *)malloc(sizeof(struct nodeFB));
    new_node->id = id;
    new_node->age = age;
    new_node->next = NULL;

    if (*head_ref == NULL || (*head_ref)->id >= id) {
        new_node->next = *head_ref;
        *head_ref = new_node;
    } else {
        struct nodeFB *current = *head_ref;
        while (current->next != NULL && current->next->id < id) {
            current = current->next;
        }
        new_node->next = current->next;
        current->next = new_node;
    }
}

static inline void insertGS(struct nodeGS **head_ref, int id) {
    struct nodeGS *new_node = (struct nodeGS *)malloc(sizeof(struct nodeGS));
    new_node->id = id;
    new_node->next = NULL;

    if (*head_ref == NULL || (*head_ref)->id <= id) {
        new_node->next = *head_ref;
        *head_ref = new_node;
    } else {
        struct nodeGS *current = *head_ref;
        while (current->next != NULL && current->next->id > id) {
            current = current->next;
        }
        new_node->next = current->next;
        current->next = new_node;
    }
}

static inline void printFB(struct nodeFB *head) {
    while (head != NULL) {
        printf("%d %d\n", head->id, head->age);
        head = head->next;
    }
    printf("\n");
}

static inline void printGS(struct nodeGS *head) {
    while (head != NULL) {
        printf("%d\n", head->id);
        head = head->next;
    }
}

static inline void createFinalList(struct newNodeFB **finalHead, struct nodeFB *firstFB, struct nodeGS *startGS) {
    struct newNodeFB *lastNode = NULL;

    while (firstFB != NULL || startGS != NULL) {
        if (firstFB != NULL) {
            struct newNodeFB *newNode = (struct newNodeFB *)malloc(sizeof(struct newNodeFB));
            newNode->id = firstFB->id;
            newNode->age = firstFB->age;
            newNode->next = NULL;

            if (*finalHead == NULL) {
                *finalHead = newNode;
            } else {
                lastNode->next = newNode;
            }
            lastNode = newNode;
            firstFB = firstFB->next;
        }

        if (startGS != NULL) {
            struct newNodeFB *newNode = (struct newNodeFB *)malloc(sizeof(struct newNodeFB));
            newNode->id = startGS->id;
            newNode->age = -1;
            newNode->next = NULL;

            if (*finalHead == NULL) {
                *finalHead = newNode;
            } else {
                lastNode->next = newNode;
            }
            lastNode = newNode;
            startGS = startGS->next;
        }
    }
}

static inline void printAll(struct newNodeFB *head) {
    struct newNodeFB *current = head;
    printf("\n");
    if (current == NULL) {
        printf("Final list is empty.\n");
        return;
    }

    while (current != NULL) {
        if (current->age != -1) {
            printf("%d %d\n", current->id, current->age);
        } else {
            printf("%d\n", current->id);
        }
        current = current->next;
    }
}

#endif
