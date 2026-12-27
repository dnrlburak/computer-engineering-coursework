#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>
#include <arpa/inet.h>

#define PORT 8080
#define BUFFER_SIZE 1024

int main() {
    int sock = 0;
    struct sockaddr_in serv_addr;
    char buffer[BUFFER_SIZE];
    char line[BUFFER_SIZE];
    double capacities[100];
    int channel_count = 0;
    double max_capacity = 0.0;
    int best_channel = -1;

        if ((sock = socket(AF_INET, SOCK_STREAM, 0)) < 0) {
        perror("Socket creation error");
        return -1;
    }

    serv_addr.sin_family = AF_INET;
    serv_addr.sin_port = htons(PORT);

    if (inet_pton(AF_INET, "127.0.0.1", &serv_addr.sin_addr) <= 0) {
        perror("Invalid address");
        return -1;
    }

    if (connect(sock, (struct sockaddr *)&serv_addr, sizeof(serv_addr)) < 0) {
        perror("Connection failed");
        return -1;
    }

        while (fgets(line, sizeof(line), stdin)) {
        if (strncmp(line, "finish", 6) == 0) {
            send(sock, "finish", strlen("finish"), 0);
            break;
        }

        send(sock, line, strlen(line), 0);
        memset(buffer, 0, BUFFER_SIZE);
        read(sock, buffer, BUFFER_SIZE);

        double capacity = atof(buffer);
        capacities[channel_count] = capacity;
        printf("%.2lf\n", capacity);

        if (capacity > max_capacity) {
            max_capacity = capacity;
            best_channel = channel_count + 1;
        }

        channel_count++;
    }
    
    printf("Selected Channel: %d\n" , best_channel);
close(sock);
return 0;
}
