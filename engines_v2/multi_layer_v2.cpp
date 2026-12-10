#include "pch.h"
#include <iostream>
#include <windows.h>
#include <math.h>
extern "C" {
	__declspec(dllexport)double* multi_layer(double* ara_initial_weights, double* cikis_initial_weights, double* send_class, int ornek_sayisi, int* gelen_sinif_no, int ara_noron, int sinif_sayisi, double max_error, int max_epoch, double learning_const) {
		double* hatalar = new double[max_epoch];
		double* ara_f_net = new double[ara_noron];
		double* cikis_f_net = new double[sinif_sayisi];
		double* cikis_delta = new double[sinif_sayisi];
		double* ara_delta = new double[ara_noron];
		int epoch = 0;
		double ornek_hatasi = 0.0;
		do {
			ornek_hatasi = 0.0;
			for (int s = 0;s < ornek_sayisi;s++) {
				for (int a = 0;a < ara_noron;a++) {
					double ara_net = 0.0;
					for (int b = 0;b < 3;b++) {
						ara_net += ara_initial_weights[a * 3 + b] * send_class[s * 3 + b];
					}
					ara_f_net[a] = (2.0 / (1.0 + exp(-ara_net))) - 1.0;
				}
				for (int c = 0;c < sinif_sayisi;c++) {
					double cikis_f_turev = 0;
					double net = 0;
					for (int d = 0;d < ara_noron;d++) {
						net += cikis_initial_weights[c * ara_noron + d] * ara_f_net[d];
					}
					cikis_f_net[c] = (2 / (1 + exp(-net))) - 1; //Bu bizim çıkışımız.
					double d;
					if (c == gelen_sinif_no[s]) {
						d = 1.0;
					}
					else d = -1.0;
					double hata = d - cikis_f_net[c];
					ornek_hatasi += 0.5 * hata * hata;
					cikis_f_turev = 0.5 * (1.0 - cikis_f_net[c] * cikis_f_net[c]);
					cikis_delta[c] = hata * cikis_f_turev;
				}
				for (int x = 0;x < ara_noron;x++) {
					double toplam = 0;
					double ara_f_turev = 0;
					for (int y = 0;y < sinif_sayisi;y++) {
						toplam += cikis_initial_weights[y * ara_noron + x] * cikis_delta[y];
					}
					ara_f_turev = 0.5 * (1.0 - ara_f_net[x] * ara_f_net[x]);
					ara_delta[x] = ara_f_turev * toplam;
				}
				for (int i = 0;i < sinif_sayisi;i++) {
					for (int j = 0;j < ara_noron;j++) {
						cikis_initial_weights[i * ara_noron + j] += learning_const * cikis_delta[i] * ara_f_net[j];
					}
				}
				for (int i = 0;i < ara_noron;i++) {
					for (int j = 0;j < 3;j++) {
						ara_initial_weights[i * 3 + j] += learning_const * ara_delta[i] * send_class[s * 3 + j];
					}
				}
			}
			ornek_hatasi /= ornek_sayisi;
			hatalar[epoch] = ornek_hatasi;
			epoch++;
		} while (ornek_hatasi > max_error && epoch < max_epoch);

		return hatalar;
	}



	__declspec(dllexport) int multi_layer_test(
		double* ara_weights,
		double* cikis_weights,
		double* x,
		int ara_noron,
		int sinif_sayisi
	) {
		double* ara_f_net = new double[ara_noron]();

		for (int a = 0; a < ara_noron; a++) {
			double ara_net = 0.0;
			for (int b = 0; b < 3; b++) {
				ara_net += ara_weights[a * 3 + b] * x[b];
			}
			ara_f_net[a] = (2.0 / (1.0 + exp(-ara_net))) - 1.0;
		}

		int en_iyi_sinif = 0;
		double en_buyuk_cikis = -2.0;
		for (int c = 0; c < sinif_sayisi; c++) {
			double net = 0.0;
			for (int d = 0; d < ara_noron; d++) {
				net += cikis_weights[c * ara_noron + d] * ara_f_net[d];
			}
			double cikis = (2.0 / (1.0 + exp(-net))) - 1.0;
			if (cikis > en_buyuk_cikis) {
				en_buyuk_cikis = cikis;
				en_iyi_sinif = c;
			}
		}


		delete[] ara_f_net;
		return en_iyi_sinif;
	}
}
