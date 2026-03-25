

#include <stdio.h>

void greetUser() {
    char name[50];
    printf("Enter your name: ");
    scanf("%s", name);
    printf("Hello, %s!\n", name);
}


int main() {
    int choice;
    printf("Welcome to DevOps C App\n");

    printf("1. Greet User\n");
    printf("2. Exit\n");
    printf("Enter choice: ");
    scanf("%d", &choice);

    if(choice == 1) {
        greetUser();
    } else {
        printf("Goodbye!\n");
    }

    return 0;
}
