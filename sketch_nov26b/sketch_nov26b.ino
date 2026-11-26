
#include "DHT.h"

int sensor = A3;
int led = 3;
int buzzer = 4;

float limite = 27.3;

DHT dht(sensor, DHT11);

bool estadoAnterior = false;
bool primeiraLeitura = true;

void setup() {
  pinMode(led, OUTPUT);
  pinMode(buzzer, OUTPUT);

  Serial.begin(9600);
  dht.begin();
}

void apitar(int quantidade) {
  for (int i = 0; i < quantidade; i++) {
    digitalWrite(buzzer, HIGH);
    delay(200);

    digitalWrite(buzzer, LOW);
    delay(200);
  }
}

void loop() {
  float temperatura = dht.readTemperature();

  if (isnan(temperatura)) {
    Serial.println("Erro ao ler o sensor!");
    delay(2000);
    return;
  }

  Serial.print("Temperatura: ");
  Serial.print(temperatura);
  Serial.println(" C");

  bool estadoAtual = (temperatura >= limite);

  digitalWrite(led, estadoAtual ? HIGH : LOW);

  if (primeiraLeitura) {
    estadoAnterior = estadoAtual;
    primeiraLeitura = false;
  }

  else if (estadoAtual != estadoAnterior) {

    if (estadoAtual) {
      Serial.println("TEMPERATURA ALTA - 3 BIPES");
      apitar(3);
    } 
    else {
      Serial.println("TEMPERATURA BAIXA - 2 BIPES");
      apitar(2);
    }

    estadoAnterior = estadoAtual;
  }

  if (estadoAtual) {
    Serial.println("LED LIGADO");
  } else {
    Serial.println("LED DESLIGADO");
  }

  delay(2000);
}
