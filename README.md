# Blue Minds — EV3 Robot | TBR 2026

🇧🇷 [Português](#português) | 🇺🇸 [English](#english)

---

## Português

### Sobre o projeto

Este repositório contém o programa em Python do robô LEGO MINDSTORMS EV3 da equipe **Blue Minds**, desenvolvido para o **Torneio Brasileiro de Robótica (TBR) 2026**.

O programa usa **EV3 MicroPython com Pybricks** para controlar o deslocamento do robô, corrigir sua trajetória com um giroscópio e movimentar os mecanismos da garra.

### Recursos

- Deslocamento para frente e para trás por uma distância em centímetros.
- Velocidade de deslocamento configurável em graus por segundo.
- Curvas controladas pelo giroscópio.
- Correção da direção durante o deslocamento.
- Movimentos para subir, descer, abrir e fechar a garra.
- Opção para aguardar o término do movimento da garra.
- Sequência principal de movimentos do Robo-2.

### Hardware e portas

| Componente | Porta |
| --- | --- |
| Motor esquerdo de tração | B |
| Motor direito de tração | C |
| Motor de subir e descer a garra | D |
| Motor de abrir e fechar a garra | A |
| Giroscópio | S1 |

O código configura um objeto `DriveBase` com rodas de 88 mm e distância entre rodas de 314 mm. As funções de movimento atuais controlam os motores diretamente e não usam os métodos desse objeto.

### Funções principais

- `andar_frente_centimetros(centimetros, velocidade_frente)` — desloca o robô para frente pela distância indicada.
- `andar_tras_centimetros(centimetros, velocidade_tras)` — desloca o robô para trás pela distância indicada.
- `andar_frente_robo2(centimetros, velocidade_frente)` — desloca o robô para frente usando os parâmetros de correção do Robo-2.
- `andar_tras_robo2(centimetros, velocidade_tras)` — desloca o robô para trás usando os parâmetros de correção do Robo-2.
- `curva_esquerda(graus_c)` — comanda uma curva usando o giroscópio. Confira o sentido físico do giro no robô.
- `curva_direita(graus)` — comanda uma curva usando o giroscópio.
- `subir_garra(rotacao=0, esperar=True)` — movimenta a garra para cima pelo número de rotações informado.
- `descer_garra(rotacao=0, esperar=True)` — movimenta a garra para baixo pelo número de rotações informado.
- `abrir_garra(rotacao=0, esperar=True)` — abre a garra pelo número de rotações informado.
- `fechar_garra(rotacao=0, esperar=True)` — fecha a garra pelo número de rotações informado.

Nas funções da garra, `esperar=True` faz o programa aguardar o término do movimento. Com `esperar=False`, o programa continua sem esperar que o motor termine.

### Exemplo de sequência

Adicione os comandos que deseja executar ao final do arquivo Python. As funções de deslocamento precisam receber a distância e a velocidade:

```python
andar_tras_centimetros(10, 300)
curva_direita(90)
subir_garra(1, esperar=True)
andar_frente_centimetros(20, 250)
```

Nesse exemplo, o robô recua 10 cm a 300 graus por segundo, faz uma curva de 90°, sobe a garra por uma rotação e avança 20 cm a 250 graus por segundo. Os valores devem ser calibrados no robô e no tapete.

### Sequência principal atual

A sequência ativa no final do arquivo executa movimentos do Robo-2: deslocamentos para trás, curvas e cinco ciclos de rotação dos motores B e C.

Outros trechos de missões estão entre aspas triplas e não são executados pelo Python.

### Requisitos

- Robô LEGO MINDSTORMS EV3.
- Cartão microSD com o sistema e o ambiente EV3 MicroPython usados pela equipe.
- Visual Studio Code configurado para conectar ao EV3 e enviar o programa.
- Motores conectados às portas B, C, D e A, conforme a tabela.
- Giroscópio conectado à porta S1.

### Observações

- Distâncias, ângulos e velocidades dependem da montagem e da calibração do robô.
- `KP` é usado nas funções padrão de deslocamento, enquanto `KP_ROBO2` é usado nas funções de deslocamento do Robo-2.
- `KI` e `KD` estão zerados no código atual.
- Algumas variáveis e funções auxiliares estão definidas, mas não são usadas pela sequência ativa.
- Teste os movimentos em uma área livre antes de executar a sequência completa.
- Confira o sentido real das curvas e dos motores da garra; ele depende da montagem do robô.

---

## English

### About the project

This repository contains the Python program for the **Blue Minds** LEGO MINDSTORMS EV3 robot, developed for the **2026 Brazilian Robotics Tournament (TBR 2026)**.

The program uses **EV3 MicroPython with Pybricks** to control the robot's movement, correct its heading with a gyroscope, and operate the gripper mechanisms.

### Features

- Forward and backward movement over a distance specified in centimeters.
- Adjustable movement speed in degrees per second.
- Gyroscope-controlled turns.
- Heading correction while driving.
- Gripper lift, lower, open, and close movements.
- An option to wait for the gripper movement to finish.
- A main sequence of Robo-2 movements.

### Hardware and ports

| Component | Port |
| --- | --- |
| Left drive motor | B |
| Right drive motor | C |
| Gripper lift motor | D |
| Gripper open/close motor | A |
| Gyroscope | S1 |

The code configures a `DriveBase` object with 88 mm wheels and a 314 mm axle track. The current movement functions control the motors directly and do not use this object's methods.

### Main functions

- `andar_frente_centimetros(centimetros, velocidade_frente)` — drives the robot forward by the specified distance.
- `andar_tras_centimetros(centimetros, velocidade_tras)` — drives the robot backward by the specified distance.
- `andar_frente_robo2(centimetros, velocidade_frente)` — drives forward using the Robo-2 correction parameters.
- `andar_tras_robo2(centimetros, velocidade_tras)` — drives backward using the Robo-2 correction parameters.
- `curva_esquerda(graus_c)` — commands a turn using the gyroscope. Check the robot's physical turning direction.
- `curva_direita(graus)` — commands a turn using the gyroscope.
- `subir_garra(rotacao=0, esperar=True)` — moves the gripper upward by the specified number of rotations.
- `descer_garra(rotacao=0, esperar=True)` — moves the gripper downward by the specified number of rotations.
- `abrir_garra(rotacao=0, esperar=True)` — opens the gripper by the specified number of rotations.
- `fechar_garra(rotacao=0, esperar=True)` — closes the gripper by the specified number of rotations.

For gripper functions, `esperar=True` makes the program wait for the movement to finish. With `esperar=False`, the program continues without waiting for the motor to finish.

### Example sequence

Add the commands you want to run at the end of the Python file. Driving functions require both distance and speed:

```python
andar_tras_centimetros(10, 300)
curva_direita(90)
subir_garra(1, esperar=True)
andar_frente_centimetros(20, 250)
```

In this example, the robot reverses 10 cm at 300 degrees per second, turns 90°, raises the gripper by one rotation, and drives forward 20 cm at 250 degrees per second. Calibrate these values on the robot and competition mat.

### Current main sequence

The active sequence at the end of the file performs Robo-2 movements: backward segments, turns, and five rotation cycles of motors B and C.

Other mission sections are enclosed in triple quotes and are not executed by Python.

### Requirements

- LEGO MINDSTORMS EV3 robot.
- microSD card with the system and EV3 MicroPython environment used by the team.
- Visual Studio Code configured to connect to the EV3 and send the program.
- Motors connected to ports B, C, D, and A as listed above.
- Gyroscope connected to port S1.

### Notes

- Distances, angles, and speeds depend on the robot's assembly and calibration.
- `KP` is used by the standard driving functions, while `KP_ROBO2` is used by the Robo-2 driving functions.
- `KI` and `KD` are set to zero in the current code.
- Some variables and helper functions are defined but are not used by the active sequence.
- Test movements in a clear area before running the full sequence.
- Check the actual turning direction and gripper motor directions, since they depend on the robot's assembly.

---

## Créditos / Credits

**Equipe / Team:** Blue Minds  
**Competição / Competition:** TBR 2026 — Torneio Brasileiro de Robótica / Brazilian Robotics Tournament
