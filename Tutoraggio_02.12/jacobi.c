#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#include <time.h>

#define N_MAX 1001 // dimensione massima della griglia (permette h fino a 0.001)

// array globali: in C vengono inizializzati a 0 e non occupano lo stack.
// Useremo solo il blocco N x N in alto a sinistra, con N <= N_MAX
double rho[N_MAX][N_MAX];
double phi[N_MAX][N_MAX];
double phi_new[N_MAX][N_MAX];

void initCharge(int N, double q, double h) {
    for (int i = 0; i < N; i++) {
        for (int j = 0; j < N; j++) {
            rho[i][j] = 0.0;
        }
    }

    // carica puntiforme al centro: densità = carica / area della cella
    rho[N / 2][N / 2] = q / (h * h);
}

// In C una funzione non può restituire un array, quindi il risultato
// viene scritto in phi_new, che passiamo come argomento.
// I bordi non vengono mai toccati e restano a 0 (Dirichlet).
void stepJacobi(int N, double h, double eps0) {
    for (int i = 1; i < N - 1; i++) {
        for (int j = 1; j < N - 1; j++) {
            phi_new[i][j] = 0.25 * (phi[i - 1][j] + phi[i + 1][j] +
                                    phi[i][j - 1] + phi[i][j + 1] +
                                    h * h * rho[i][j] / eps0);
        }
    }
}

void Solve(int N, double h, double eps0, int N_iter, double tresh) {
    int converged = 0;

    for (int n = 1; n <= N_iter; n++) {
        stepJacobi(N, h, eps0);

        // massimo cambiamento in valore assoluto e aggiornamento di phi
        double maxDelta = 0.0;
        for (int i = 0; i < N; i++) {
            for (int j = 0; j < N; j++) {
                double delta = fabs(phi_new[i][j] - phi[i][j]);
                if (delta > maxDelta) {
                    maxDelta = delta;
                }
                phi[i][j] = phi_new[i][j];
            }
        }

        if (maxDelta < tresh) {
            printf("Convergenza raggiunta dopo %d iterazioni\n", n);
            converged = 1;
            break;
        }
    }

    if (!converged) {
        printf("Convergenza NON raggiunta dopo %d iterazioni\n", N_iter);
    }
}

void savePhi(int N, const char *filename) {
    FILE *f = fopen(filename, "w");
    if (f == NULL) {
        printf("Impossibile aprire il file %s\n", filename);
        return;
    }

    for (int i = 0; i < N; i++) {
        for (int j = 0; j < N; j++) {
            fprintf(f, "%.8e ", phi[i][j]);
        }
        fprintf(f, "\n");
    }

    fclose(f);
}

int main(void) {
    ///////////////////////////
    // costanti & parametri //
    ///////////////////////////

    double L = 1.0;  // m
    double h = 0.02; // m
    // +0.5 per arrotondare al più vicino invece di troncare
    int N = (int)(L / h + 0.5) + 1;

    // unità adimensionali: phi è misurato in unità di q/eps0
    double q = 1.0;
    double eps0 = 1.0;

    int N_iter = 100000;
    double thresh = 1e-7;

    // controlli sulla griglia
    if (N > N_MAX) {
        printf("N = %d supera N_MAX = %d: aumenta N_MAX e ricompila\n", N,
               N_MAX);
        return 1;
    }
    if (N % 2 == 0) {
        printf("N = %d è pari: serve N dispari per avere un punto al centro\n",
               N);
        return 1;
    }

    initCharge(N, q, h);

    clock_t t_start = clock();
    Solve(N, h, eps0, N_iter, thresh);
    double elapsed = (double)(clock() - t_start) / CLOCKS_PER_SEC;
    printf("Tempo di calcolo: %.2f s\n", elapsed);

    savePhi(N, "phi.txt");

    return 0;
}
