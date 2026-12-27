#include <stdio.h>
#include <stdlib.h>


typedef struct Node {
    int data;
    struct Node* left;
    struct Node* right;
} Node;


Node* createNode(int data) {
    Node* newNode = (Node*)malloc(sizeof(Node));
    newNode->data = data;
    newNode->left = NULL;
    newNode->right = NULL;
    return newNode;
}


Node* insert(Node* root, int data) {
    if (root == NULL)
        return createNode(data);

    if (data < root->data)
        root->left = insert(root->left, data);
    else if (data > root->data)
        root->right = insert(root->right, data);

    return root;
}


int height(Node* root) {
    if (root == NULL)
        return 0;
    int leftHeight = height(root->left);
    int rightHeight = height(root->right);
    return 1 + (leftHeight > rightHeight ? leftHeight : rightHeight);
}

// Belirli bir seviyedeki düğümleri yazdırma
void printGivenLevel(Node* root, int level, Node* parent, char pos) {
    if (root == NULL)
        return;

    if (level == 1) {
        printf("%d", root->data);

        // Kök düğüm için ebeveyn yazdırma
        if (parent != NULL)
            printf(" (%d %c)", parent->data, pos);

        int balanceFactor = height(root->left) - height(root->right);
        printf(" (%d B) ", balanceFactor);
    } else if (level > 1) {
        printGivenLevel(root->left, level - 1, root, 'L');
        printGivenLevel(root->right, level - 1, root, 'R');
    }
}

// Level-order traversal (seviye sıralı gezinti)
void printLevelOrder(Node* root) {
    int h = height(root);
    for (int i = 1; i <= h; i++) {
        printGivenLevel(root, i, NULL, ' ');
        printf("\n");  // Her seviye için yeni satır
    }
}

int main() {
    Node* root = NULL;
    int data;

    // Input alma ve ağacı oluşturma
    while (1) {
        scanf("%d", &data);
        if (data == -2)
            break;
        if (data != -1)
            root = insert(root, data);
    }

    // Ağacı level-order sırasına göre yazdırma
    printLevelOrder(root);
		
    return 0;
}
