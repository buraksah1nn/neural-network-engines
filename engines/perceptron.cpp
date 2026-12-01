#include <iostream>
#include <locale.h>
using namespace std;
void perceptron_rule(double initial_weights[2], double& initial_bias, double w[][2], int d[], double learning_const, int nokta_sayisi) {
	for (int epoch = 0;epoch < 1000;epoch++) {
		cout << "--- " << epoch + 1 << ". Tur ---" << endl;
		int toplam_hata = 0;
		for (int i = 0;i < nokta_sayisi;i++) {
			double net = 0;
			int o = 0;
			for (int j = 0;j < 2;j++) {
				net += initial_weights[j] * w[i][j];
			}
			net += initial_bias;
			if (net > 0) {
				o = 1;
			}
			else {
				o = -1;
			}
			if (o != d[i]) {
				toplam_hata++;
				cout << "Nokta " << i+1 << ". ağırlığa göre guncellendi." << endl;
				for (int k = 0;k < 2;k++) {
					initial_weights[k] = initial_weights[k] + ((d[i] - o) * learning_const * w[i][k]);
				}
				initial_bias = initial_bias + ((d[i] - o) * learning_const * 1);
			}
			else {
				cout << "Beklenen ağırlık ile " << i + 1 << ".noktanın ağırlığı karşılaştırıldı.Güncellemeye gerek yok.\n";
			}
		}
		if (toplam_hata == 0) break;
		cout << "\n--Ara değerler--\n";
		for (int a = 0;a < 2;a++) {
			cout << initial_weights[a] << endl;
		}
		cout << initial_bias << "\n";
		cout << "\n";
	}
	cout << "\n---Final ağırlıklar---\n";
	for (int a = 0;a < 2;a++) {
		cout << initial_weights[a] << endl;
	}
	cout << initial_bias << "\n";
}
int main() {
	setlocale(LC_ALL, "Turkish");
	double initial_weights[2] = { 0,0 };
	double my_weights[][2] = { { 0,0 },{ 0,1 },{ 1,0 },{ 1,1 } };
	double initial_bias = 0;
	int initial_d[4] = { -1, -1, -1, 1 };
	double my_learning_const = 0.3;
	int ornek_sayisi = 4;
	perceptron_rule(initial_weights, initial_bias, my_weights, initial_d, my_learning_const,ornek_sayisi);
