#include <mpi.h>
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>

int main(int argc, char** argv) {
    int rank, size;
    int *array_local, *array;
    int soma_local, soma;
    int tamanho = 8;
    int tamanho_local;

    MPI_Init(&argc, &argv); // inicia o MPI
    MPI_Comm_rank(MPI_COMM_WORLD, &rank); // descobre o rank do processo atual
    MPI_Comm_size(MPI_COMM_WORLD, &size); // verifica quantos processos existem

    tamanho_local = tamanho / size; // quantidade de valores que cada worker vai somar
    array_local = (int*)malloc(tamanho_local * sizeof(int)); // criação do array dos valores de cada worker

    if (rank == 0) { // Só o rank 0 cria e preenche o array completo
        array = (int*)malloc(tamanho * sizeof(int)); // cria o array
        printf("Array: ");
        for (int i = 0; i < tamanho; i++) {
            array[i] = i + 1;
            printf("%d ", array[i]);
        }
        printf("\n");
    }

    MPI_Scatter(array, tamanho_local, MPI_INT, array_local, tamanho_local, MPI_INT, 0, MPI_COMM_WORLD); // distribui o array, o rank 0 divide array em blocos de tamanho_local e envia um bloco para cada processo (inclusive ele mesmo), que o recebe em array_local
    soma_local = 0; // zera o acumulador da soma do pedaço desse processo
    printf("Array recebido pelo rank %2d: ", rank);
    for (int i = 0; i < tamanho_local; i++) { // soma tudo
        printf("%3d ", array_local[i]);
        soma_local += array_local[i];
    }
    printf("-- soma local: %4d\n", soma_local);

    MPI_Reduce(&soma_local, &soma, 1, MPI_INT, MPI_SUM, 0, MPI_COMM_WORLD); // pega a soma de todos e retorna para o rank 0

    if (rank == 0) { // só o rank 0 tem a soma total, imprime e compara com os resultados
        printf("Soma do array: %d\n", soma);
        printf("Valor esperado: %d\n", tamanho * (tamanho + 1) / 2);
        free(array);
    }

    free(array_local);
    MPI_Finalize(); // finaliza o MPI (Message Passing Interface)
}