#include "pch.h"
#include <math.h>

extern "C" { //öğrenme yapılır.
    __declspec(dllexport) double* delta_rule(double* weights, double* send_class, int* gelen_sinif_no, int ornek_sayisi, int sinif_sayisi, int ozellik_sayisi, double learning_const, double max_error, int max_epoch) {
        double* hatalar = new double[max_epoch];
        double toplam_hata = 0.0;
        int epoch = 0;

        do {
            toplam_hata = 0.0;

            for (int s = 0; s < ornek_sayisi; s++) {
                for (int a = 0; a < sinif_sayisi; a++) {
                    double net = 0.0;
                    for (int b = 0; b < ozellik_sayisi; b++) {
                        net += weights[a * ozellik_sayisi + b] * send_class[s * ozellik_sayisi + b];
                    }

                    double f_net = (2.0 / (1.0 + exp(-net))) - 1.0;
                    double d;
                    if (a == gelen_sinif_no[s]) {
                        d = 1.0;
                    }
                    else {
                        d = -1.0;
                    }

                    double hata = d - f_net;
                    toplam_hata += 0.5 * hata * hata;

                    double f_turev = 0.5 * (1.0 - f_net * f_net);
                    for (int c = 0; c < ozellik_sayisi; c++) {
                        weights[a * ozellik_sayisi + c] += learning_const * hata * f_turev * send_class[s * ozellik_sayisi + c];
                    }
                }
            }

            toplam_hata /= ornek_sayisi;
            hatalar[epoch] = toplam_hata;
            epoch++;

        } while (toplam_hata > max_error && epoch < max_epoch);

        return hatalar;
    }

    __declspec(dllexport) int test_point(double* weights, double* x, int sinif_sayisi, int ozellik_sayisi) { //bütün noktalar test edilir.
        int kazanan_sinif = 0;
        double en_yuksek = -2.0; //Bipolar sigmoid fonksiyon -1 1 aralığında çıktı üretir. İlk çıktımızı -2 verelim ki ilk sınıfın ürettiği sonuç her türlü büyük çıkıp ilk aday olarak kaydolsun   

        for (int a = 0; a < sinif_sayisi; a++) {
            double net = 0.0;
            for (int b = 0; b < ozellik_sayisi; b++) {
                net += weights[a * ozellik_sayisi + b] * x[b];
            }
            double f_net = (2.0 / (1.0 + exp(-net))) - 1.0;
            if (f_net > en_yuksek) {  //kazananı belirle
                en_yuksek = f_net;
                kazanan_sinif = a;
            }
        }
        return kazanan_sinif;
    }
}
