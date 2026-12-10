#include "pch.h"
#include <iostream>
#include <windows.h>
#include <math.h>
using namespace std;
double delta_rule(double ara_initial_weights[3][3], double cikis_initial_weights[3][3], double send_class[3], int sinif_no) {
	double learning_const = 0.5;
	double ornek_hatasi = 0.0;
	double ara_f_net[3] = {};
	double cikis_f_net[3] = {};
	double cikis_delta[3] = {};
	double ara_delta[3] = {};
	for (int a = 0;a < 3;a++) {
		double ara_net = 0;
		for (int b = 0;b < 3;b++) {
			ara_net += ara_initial_weights[a][b] * send_class[b];
		}
		ara_f_net[a] = (2 / (1 + exp(-ara_net))) - 1;
	}
	for (int c = 0;c < 3;c++) {
		double cikis_f_turev = 0;
		double net = 0;
		for (int d = 0;d < 3;d++) {
			net += cikis_initial_weights[c][d] * ara_f_net[d];
		}
		cikis_f_net[c] = (2 / (1 + exp(-net))) - 1; //Bu bizim çıkışımız.
		double d;
		if (c == sinif_no) {
			d = 1.0;
		}
		else d = -1.0;
		double hata = d - cikis_f_net[c];
		ornek_hatasi += 0.5 * hata * hata;
		cikis_f_turev = 0.5 * (1.0 - cikis_f_net[c] * cikis_f_net[c]);
		cikis_delta[c] = hata * cikis_f_turev;
	}
	for (int x = 0;x < 3;x++) {
		double toplam = 0;
		double ara_f_turev = 0;
		for (int y = 0;y < 3;y++) {
			toplam += cikis_initial_weights[y][x] * cikis_delta[y];
		}
		ara_f_turev = 0.5 * (1.0 - ara_f_net[x] * ara_f_net[x]);
		ara_delta[x] = ara_f_turev * toplam;
	}
	for (int i = 0;i < 3;i++) {
		for (int j = 0;j < 3;j++) {
			cikis_initial_weights[i][j] += learning_const * cikis_delta[i] * ara_f_net[j];
			ara_initial_weights[i][j] += learning_const * ara_delta[i] * send_class[j];
		}
	}
	return ornek_hatasi;
}

int main() {
	SetConsoleOutputCP(CP_UTF8);

	double ara_initial_weights[3][3] = {
		{ 0.2, -0.3,  0.1 },
		{ -0.4, 0.5, -0.2 },
		{ 0.3,  0.1, -0.5 }
	};

	double cikis_initial_weights[3][3] = {
		{ -0.2, 0.4, -0.1 },
		{ 0.5, -0.3,  0.2 },
		{ -0.1, 0.2,  0.4 }
	};

	double class1[3] = { 2, 4, 1 };
	double class2[3] = { 1, -2, 1 };
	double class3[3] = { -4, 2, 1 };

	double max_error = 0.01;
	double toplam_hata = 1.0;
	int epoch = 0;
	int max_epoch = 1000;

	while (toplam_hata > max_error && epoch < max_epoch) {
		toplam_hata = 0.0;
		toplam_hata += delta_rule(ara_initial_weights, cikis_initial_weights, class1, 0);
		toplam_hata += delta_rule(ara_initial_weights, cikis_initial_weights, class2, 1);
		toplam_hata += delta_rule(ara_initial_weights, cikis_initial_weights, class3, 2);
		epoch++;
	}

	cout << "Eğitim " << epoch << " epoch sürdü." << endl;
	cout << "Son toplam hata: " << toplam_hata << endl << endl;

	cout << "Güncel Ara Katman Ağırlıkları:" << endl;
	for (int a = 0; a < 3; a++) {
		for (int b = 0; b < 3; b++) {
			cout << ara_initial_weights[a][b] << "\t";
		}
		cout << endl;
	}

	cout << endl << "Güncel Çıkış Katmanı Ağırlıkları:" << endl;
	for (int a = 0; a < 3; a++) {
		for (int b = 0; b < 3; b++) {
			cout << cikis_initial_weights[a][b] << "\t";
		}
		cout << endl;
	}

	return 0;
}