

#include <stdio.h>

void greetUser() {
    char name[50];
    printf("Enter your name: ");
    scanf("%s", name);
    printf("Hello, %s!\n", name);
}

int main() {
    printf("Welcome to DevOps C App\n");
    greetUser();

    int x, y;
    printf("Enter two numbers: ");
    scanf("%d %d", &x, &y);

    printf("Sum = %d\n", add(x, y));

    return 0;
}
int add(int a, int b) {
    return a + b;
}

