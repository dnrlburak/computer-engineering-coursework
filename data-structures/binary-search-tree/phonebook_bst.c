#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MAX 100

struct node {
    char personName[MAX];
    int phoneNumber;
    struct node *left;
    struct node *right;
};


struct node *tree = NULL;


void create_tree() {
    tree = NULL;
}


struct node* insertElement(struct node *tree, int phone, char *pName) {
    struct node *ptr;
    ptr = (struct node*)malloc(sizeof(struct node));
    strcpy(ptr->personName, pName); 
    ptr->phoneNumber = phone;     
    ptr->left = NULL;
    ptr->right = NULL;

    if (tree == NULL) {
        tree = ptr; 
    } else {
      
        if (strcmp(pName, tree->personName) < 0) {
            tree->left = insertElement(tree->left, phone, pName);
        } else if (strcmp(pName, tree->personName) > 0) {
            tree->right = insertElement(tree->right, phone, pName);
        }
    }
    return tree;
}

int searchAndPrint(struct node *tree, char *temp) {
    if (tree == NULL)
        return 0;  

    int found = 0; 

   
    found += searchAndPrint(tree->left, temp);

   
    if (strncmp(tree->personName, temp, strlen(temp)) == 0) {
        printf("%s\n", tree->personName);
        found += 1;  
    }


    found += searchAndPrint(tree->right, temp);

    return found;  
}

int main() {
    char name[MAX];
    int phone;
    char prefix[MAX];

    create_tree();

  
    
    
    while (1) {
       
        scanf("%s", name);
        if (strcmp(name, "-1") == 0)
            break;

        
        scanf("%d", &phone);

        tree = insertElement(tree, phone, name);
    }

	while (1) {
		scanf("%s", prefix);
			
		if (strcmp(prefix, "-1") == 0)
		    break;
		    
		
		int matchCount = searchAndPrint(tree, prefix);
		
			
		
		if (matchCount == 1) {
			
		    break; 
		}
		
	
		if (matchCount == 0) {
		    printf("nobody\n");
		    break;
		}
    }

	
 

    return 0;
}
