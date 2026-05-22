# Lab 2: Telemetria e Processamento de Eventos em Alta Velocidade

Pipeline de telemetria em tempo real simulando sensores IoT com arquitetura orientada a eventos.

## Arquitetura
Raspberry Pi 4B        Notebook
[sensor.py]  →  MQTT  →  [bridge.py]  →  Redpanda  →  [consumer.py]  →  InfluxDB

## Tecnologias
- **Mosquitto** — broker MQTT rodando no Raspberry Pi
- **Paho MQTT** — cliente MQTT em Python
- **Redpanda** — fila de streaming compatível com Kafka
- **InfluxDB 2.7** — banco de séries temporais
- **Docker Compose** — orquestração dos serviços

## Infraestrutura

### Raspberry Pi 4B
- Broker MQTT (Mosquitto)
- Simulador de sensores (`sensor.py`)

### Notebook
- Redpanda + InfluxDB via Docker
- Bridge MQTT → Redpanda (`bridge.py`)
- Consumer Redpanda → InfluxDB (`consumer.py`)

## Como rodar

### 1. Sobe os serviços no notebook
```bash
docker compose up -d
```

### 2. Inicia o simulador no Raspberry Pi
```bash
python3 sensor.py
```

### 3. Inicia a bridge no notebook
```bash
python bridge.py
```

### 4. Inicia o consumer no notebook
```bash
python consumer.py
```

### 5. Visualiza os dados
Acessa `http://localhost:8086` com `admin` / `admin123`

## Estrutura
lab-telemetria/
├── docker-compose.yml   # Redpanda + InfluxDB
├── bridge.py            # MQTT → Redpanda
├── consumer.py          # Redpanda → InfluxDB
└── sensor.py            # Simulador (roda no Pi)
