#include <iostream>
#include <windows.h>
#include <math.h>
using namespace std;
double delta_rule(double initial_weights[3][3], double send_class[3],int sinif_no) {
	double learning_const = 0.5;
	double ornek_hatasi = 0.0;
	for (int a = 0;a < 3;a++) {
		double net = 0;
		for (int b = 0;b < 3;b++) {
			net += initial_weights[a][b] * send_class[b];
		}
		double f_net = (2 / (1 + exp(-net))) - 1;
		double d;
		if (a == sinif_no) {
			d = 1.0;
		}
		else d = -1.0;
		double hata = d - f_net;
		ornek_hatasi += 0.5 * hata * hata;
		double f_turev = 0.5 * (1.0 - f_net * f_net);
		for (int c = 0;c < 3;c++) {
			initial_weights[a][c] += learning_const * hata * f_turev * send_class[c];
		}

	}
	return ornek_hatasi;
}
int main() {
	SetConsoleOutputCP(CP_UTF8);
	double initial_weights[3][3] = { { 1, 1, -5 },{ 1, -1, -4 },{ -2, -1, 2 } };
	double class1[3] = { 2, 4, 1 };
	double class2[3] = { 1, -2, 1 };
	double class3[3] = { -4, 2, 1 };
	double max_error = 0.01;
	double toplam_hata = 1.0;
	int epoch = 0;
	int max_epoch = 1000;
	while (toplam_hata > max_error && epoch < max_epoch) {
		toplam_hata = 0.0; 
		toplam_hata += delta_rule(initial_weights, class1, 0);
		toplam_hata += delta_rule(initial_weights, class2, 1);
		toplam_hata += delta_rule(initial_weights, class3, 2);
		epoch++;
	}
	cout << "Eğitim " << epoch << " epoch sürdü." << endl;
	cout << "Son toplam hata: " << toplam_hata << endl << endl;
	cout << "Güncel Ağırlıklar (w1, w2, bias):" << endl;
	for (int a = 0; a < 3; a++) {
		for (int b = 0; b < 3; b++) {
			cout << initial_weights[a][b] << "\t";
		}
		cout << endl;
	}
	return 0;
}
