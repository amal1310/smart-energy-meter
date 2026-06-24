# AI-Enabled Smart Energy Monitoring and Control System

## 📖 Project Overview

The AI-Enabled Smart Energy Monitoring and Control System is an IoT-based solution designed to monitor, analyze, and control electrical energy consumption in real time.

The system consists of a **Smart Meter (Central Unit)** and multiple **Smart Plugs (Node Units)** connected through the MQTT protocol. A Raspberry Pi acts as the central server, MQTT broker, data logger, and Edge AI processing unit.

The project combines **Embedded Systems**, **IoT**, **Power Monitoring**, **Web Technologies**, and **Artificial Intelligence** to provide intelligent energy management and predictive analytics.

---

## 🎯 Objectives

- Monitor real-time electrical parameters.
- Measure voltage, current, power, energy, frequency, and power factor.
- Detect leakage current and electrical faults.
- Control connected appliances remotely.
- Store and analyze energy consumption data.
- Predict electricity consumption and cost using AI.
- Develop an intelligent smart home energy management platform.

---

## 🏗️ System Architecture

```text
+----------------------+
|    Smart Plug #1     |
|       ESP32          |
|     PZEM004T         |
|     ZMCT103C         |
+----------+-----------+
           |
           | MQTT
           |
+----------v-----------+
|                     |
|    Raspberry Pi 4   |
|   MQTT Broker       |
|   Data Logger       |
|   AI Engine         |
|   Web Dashboard     |
|                     |
+----------+----------+
           |
           | MQTT
           |
+----------v-----------+
|    Smart Plug #2     |
|       ESP32          |
|     PZEM004T         |
|     ZMCT103C         |
+----------------------+
```

---

## 🔧 Hardware Components

### Smart Plug Unit

| Component | Description |
|------------|-------------|
| ESP32 DevKit | Main Controller |
| PZEM004T V3.0 | Energy Meter |
| ZMCT103C HW-666 | Leakage Current Sensor |
| Relay Module | Load Control |
| AC Socket | Appliance Connection |
| Power Supply Module | ESP32 Power Source |

---

### Smart Meter Unit

| Component | Description |
|------------|-------------|
| Raspberry Pi 4 | Central Controller |
| Mosquitto MQTT Broker | Communication Server |
| Storage Device | Data Logging |
| Web Dashboard | Monitoring Interface |

---

## 📊 Parameters Measured

### PZEM004T V3.0

Measures:

- Voltage (V)
- Current (A)
- Active Power (W)
- Energy Consumption (kWh)
- Frequency (Hz)
- Power Factor

---

### ZMCT103C CT Sensor

Measures:

- Leakage Current
- Fault Current Detection
- Earth Leakage Monitoring

---

## 🔌 ESP32 Pin Configuration

### UART Connection (PZEM004T)

| ESP32 Pin | PZEM Pin |
|-----------|----------|
| GPIO16 | RX |
| GPIO17 | TX |

---

### Leakage Sensor

| ESP32 Pin | Function |
|-----------|-----------|
| GPIO34 | Analog Input |

---

### Relay Control

| ESP32 Pin | Function |
|-----------|-----------|
| GPIO19 | Relay Control |

---

### I2C Interface

| ESP32 Pin | Function |
|-----------|-----------|
| GPIO21 | SDA |
| GPIO22 | SCL |

---

## 📡 MQTT Communication

### MQTT Broker

- Raspberry Pi 4
- Mosquitto MQTT Broker

---

### Topics

#### Data Publishing

```text
energy/meter1
energy/meter2
```

#### Relay Control

```text
energy/meter1/relay
energy/meter2/relay
```

---

## 🌐 Dashboard Features

- Real-Time Voltage Monitoring
- Real-Time Current Monitoring
- Power Consumption Display
- Energy Usage Statistics
- Relay Control
- Leakage Current Alerts
- Historical Data Visualization
- Device Status Monitoring

---

## 🤖 Artificial Intelligence Features

### Energy Consumption Prediction

Predict future energy consumption based on historical usage patterns.

### Electricity Cost Prediction

Estimate future electricity costs using machine learning models.

### Leakage Detection

Identify abnormal leakage current conditions.

### Appliance Usage Analysis

Analyze energy consumption patterns of connected appliances.

### Predictive Maintenance

Detect potential electrical faults before failure.

---

## 🧠 Machine Learning Models

Models Evaluated:

- Random Forest Regressor
- XGBoost Regressor
- MultiOutput Regressor

Features Used:

- Voltage
- Current
- Power
- Frequency
- Power Factor
- Energy Consumption
- Leakage Current

Predicted Outputs:

- Electricity Cost
- Future Energy Usage
- Fault Detection Indicators

---

## 📁 Project Structure

```text
Smart-Energy-Monitoring-System/
│
├── README.md
│
├── Smart_Plug/
│   ├── ESP32_Firmware/
│   ├── PZEM004T/
│   ├── ZMCT103C/
│   └── Relay_Control/
│
├── Smart_Meter/
│   ├── RaspberryPi/
│   ├── MQTT_Broker/
│   ├── Dashboard/
│   └── Data_Logging/
│
├── AI_Model/
│   ├── Dataset/
│   ├── Training/
│   ├── Prediction/
│   └── Cost_Estimation/
│
├── Documentation/
│   ├── Project_Report.pdf
│   ├── Circuit_Diagram.pdf
│   └── Testing_Results.pdf
│
└── Images/
    ├── System_Architecture.png
    ├── Smart_Plug.jpg
    ├── Smart_Meter.jpg
    └── Dashboard.png
```

---

## 🛡 Safety Features

- Overload Detection
- Leakage Current Detection
- Relay-Based Load Isolation
- Fault Monitoring
- Device Health Monitoring

---

## 🚀 Future Enhancements

- Mobile Application
- Cloud Connectivity
- Voice Assistant Integration
- Edge AI Analytics
- Smart Home Automation
- Energy Optimization Algorithms
- Renewable Energy Integration
- Solar Monitoring Support

---

## 🎓 Applications

- Smart Homes
- Industrial Energy Monitoring
- Office Energy Management
- Smart Buildings
- Educational Research
- IoT and AI-Based Energy Systems

---

## 🏆 Key Technologies

- ESP32
- Raspberry Pi 4
- MQTT
- Mosquitto
- PZEM004T V3.0
- ZMCT103C
- Python
- HTML/CSS/JavaScript
- Machine Learning
- Edge AI
- IoT

---

## 👨‍💻 Author

**Amal M**

Embedded Systems Engineer | AI Engineer

### Skills

- Embedded Systems
- Internet of Things (IoT)
- Power Electronics
- Machine Learning
- Artificial Intelligence
- Edge AI
- Data Science

---

## 📜 License

This project is developed for educational, research, and prototype development purposes.

© 2026 Amal M. All Rights Reserved.
