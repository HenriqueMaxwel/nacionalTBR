#!/usr/bin/env pybricks-micropython
# Informa ao sistema EV3 que este programa deve ser executado com Pybricks MicroPython.
# Tells the EV3 system to run this program with Pybricks MicroPython.

# Importa as classes e funções Pybricks usadas neste programa.
# Imports the Pybricks classes and functions used in this program.
from pybricks.hubs import EV3Brick
from pybricks.ev3devices import Motor, GyroSensor
from pybricks.parameters import Port, Stop
from pybricks.tools import wait, StopWatch
from pybricks.robotics import DriveBase
from pybricks.parameters import Port, Stop, Button
# Cria um cronômetro; o tempo é exibido em milissegundos.
# Creates a stopwatch; elapsed time is displayed in milliseconds.
cronometro = StopWatch()

# Cria o objeto que representa o bloco EV3.
# Creates the object that represents the EV3 Brick.
ev3 = EV3Brick()

# Configura os motores de tração e o giroscópio nas portas utilizadas.
# Configures the drive motors and gyroscope on the ports used.
motor_esquerdo = Motor(Port.B)
motor_direito = Motor(Port.C)
giroscopio = GyroSensor(Port.S1)

# Inicializa as referências dos motores da garra como None; os objetos Motor
# são criados nos blocos try e também dentro das funções da garra.
# Initializes the gripper motor references as None; Motor objects are created
# in the try blocks and also inside the gripper functions.
motor_garra_desce_sobe = None
motor_garra_abre_fecha = None

try:
    motor_garra_desce_sobe = Motor(Port.D)
    motor_garra_desce_sobe is not None
    print("Motor D conectado")
except OSError:
    # A inicialização do motor D falhou; o programa continua e exibe o aviso.
    # Motor D initialization failed; the program continues and displays a warning.
    print("Motor D não conectado")
try:
    motor_garra_abre_fecha = Motor(Port.A)
    motor_garra_abre_fecha is not None
    print("Motor A conectado")
except OSError:
    # A inicialização do motor A falhou; o programa continua e exibe o aviso.
    # Motor A initialization failed; the program continues and displays a warning.
    print("Motor A não conectado")

# Define a geometria do robô em milímetros: diâmetro da roda e distância entre rodas.
# Define the robot geometry in millimeters: wheel diameter and axle track.
# Este objeto está configurado, mas as funções de movimento abaixo controlam
# os motores diretamente e não usam os métodos do DriveBase.
# This object is configured, but the movement functions below control
# the motors directly and do not use DriveBase methods.
robo = DriveBase(
    motor_esquerdo,
    motor_direito,
    wheel_diameter=88,
    axle_track=314,
)

# Ganhos usados nas correções de direção das rotinas de deslocamento.
# Gains used for heading corrections in the driving routines.
# KP multiplica o erro atual do giroscópio; KI e KD estão zerados,
# então os termos integral e derivativo não contribuem para a correção final.
# KP multiplies the current gyroscope error; KI and KD are zero,
# so the integral and derivative terms do not contribute to the final correction.
KP = 4
KI = 0
KD = 0

velocidade_min_curva = 2000  # Variável definida, mas não utilizada no código atual.
KP_ROBO2 = 8  # Ganho proporcional usado nas correções de direção das funções Robo-2.

def limitar(valor, minimo, maximo):
    """
    Retorna valor limitado entre minimo e maximo.
    Returns valor clamped between minimo and maximo.

    Esta função está definida, mas não é chamada no programa atual.
    This function is defined but is not called in the current program.
    """
    return max(minimo, min(maximo, valor))


def curva_esquerda(graus_c):
    """
    Aciona os motores B e C em sentidos opostos até a leitura atingir o alvo.
    Drives motors B and C in opposite directions until the reading reaches the target.

    O sentido físico da curva depende da montagem dos motores e deve ser
    confirmado no robô; o nome da função é curva_esquerda.
    The physical turn direction depends on the motor setup and should be
    confirmed on the robot; this function is named curva_esquerda.
    """
    # Zera a leitura do giroscópio para medir a curva a partir da posição atual.
    # Resets the gyroscope reading to measure the turn from the current position.
    giroscopio.reset_angle(0)
    
    # Continua enquanto o valor absoluto do ângulo medido for menor que o alvo.
    # Continue while the absolute measured angle is smaller than the target.
    while abs(giroscopio.angle()) < abs(graus_c):
        # Guarda a leitura atual do giroscópio.
        # Stores the current gyroscope reading.
        angulo_C = giroscopio.angle()
    
        # Calcula uma velocidade proporcional à diferença entre o alvo e o ângulo atual.
        # Calculates a speed proportional to the difference between target and current angle.
        velocidade_C = (graus_c - angulo_C) * 3
        # Se angulo_C - graus_c for menor que 10, substitui a velocidade por 100.
        # If angulo_C - graus_c is less than 10, replaces the speed with 100.
        if angulo_C - graus_c < 10:
            velocidade_C = 100

        # Envia comandos opostos aos motores B e C, em graus por segundo.
        # Sends opposite commands to motors B and C, in degrees per second.
        motor_esquerdo.run(-velocidade_C)
        motor_direito.run(velocidade_C)
    
        # Aguarda 10 milissegundos antes da próxima leitura e atualização.
        # Waits 10 milliseconds before the next reading and update.
        wait(10)
    
        # Aplica o freio aos dois motores ao atingir o ângulo-alvo.
        # Applies the brake to both motors once the target angle is reached.
    motor_esquerdo.stop(Stop.BRAKE)
    motor_direito.stop(Stop.BRAKE)


def curva_direita(graus):
    """
    Gira o robô para a direita até o giroscópio atingir o ângulo solicitado.
    Turns the robot right until the gyroscope reaches the requested angle.

    O sinal das velocidades dos motores faz o motor esquerdo girar para frente
    e o direito para trás, girando o robô para a direita.
    The motor speed signs make the left motor run forward and the right motor
    run backward, turning the robot right.
    """
    # Zera a leitura do giroscópio para medir a curva a partir da posição atual.
    # Resets the gyroscope reading to measure the turn from the current position.
    giroscopio.reset_angle(0)

    # Continua enquanto o valor absoluto do ângulo medido for menor que o alvo.
    # Continue while the absolute measured angle is smaller than the target.
    while abs(giroscopio.angle()) < abs(graus):
        # Guarda a leitura atual do giroscópio.
        # Stores the current gyroscope reading.
        angulo = giroscopio.angle()

        # Este bloco entre aspas triplas é texto e não executa comandos Python.
        # This triple-quoted block is text and does not execute Python commands.
        '''if abs(angulo) < 10:
            motor_esquerdo.run(2000)
            motor_direito.run(-2000)
        elif abs(angulo) > 10:
            motor_esquerdo.run(2000)
            motor_direito.run(-2000)'''

        # Calcula uma velocidade proporcional à diferença entre o alvo e o ângulo atual.
        # Calculates a speed proportional to the difference between target and current angle.
        # A linha comentada abaixo não é executada.
        # The commented line below is not executed.
        #if angulo - graus < 10:
        velocidade_B = (graus - angulo) * 3
        # Se angulo - graus for menor que 10, substitui a velocidade por 100.
        # If angulo - graus is less than 10, replaces the speed with 100.
        if angulo - graus < 10:
            velocidade_B = 100

        # Envia comandos opostos aos motores B e C, em graus por segundo.
        # Sends opposite commands to motors B and C, in degrees per second.
        motor_esquerdo.run(velocidade_B)
        motor_direito.run(-velocidade_B)

        # Aguarda 10 milissegundos antes da próxima leitura e atualização.
        # Waits 10 milliseconds before the next reading and update.
        wait(10)

    # Aplica o freio aos dois motores ao atingir o ângulo-alvo.
    # Applies the brake to both motors once the target angle is reached.
    motor_esquerdo.stop(Stop.BRAKE)
    motor_direito.stop(Stop.BRAKE)


def andar_frente_centimetros(centimetros, velocidade_frente):
    """
    Move o robô para frente pela distância informada em centímetros.
    Drive the robot forward by the specified distance in centimeters.
    """
    # Zera os encoders dos motores e o ângulo do giroscópio antes do movimento.
    # Resets the motor encoders and gyroscope angle before moving.
    motor_esquerdo.reset_angle(0)
    motor_direito.reset_angle(0)
    giroscopio.reset_angle(0)

    # Converte a distância em centímetros para graus de rotação do motor.
    # Converts the distance in centimeters to motor rotation degrees.
    # A fórmula usa o diâmetro de roda de 8,8 cm e pi aproximado como 3.14.
    # The formula uses an 8.8 cm wheel diameter and an approximate value of pi (3.14).
    alvo = centimetros * 360 / 8.8 / 3.14

    # Inicializa o acumulador integral e o erro da iteração anterior.
    # Initializes the integral accumulator and the previous iteration's error.
    integral = 0
    last_error = 0

    # Usa o encoder do motor direito para decidir quando a distância foi percorrida.
    # Uses the right motor encoder to determine when the target distance has been reached.
    while abs(motor_esquerdo.angle()) < abs(alvo):
        # Mede o desvio do robô em relação ao ângulo zero.
        # Measures the robot's heading deviation from zero degrees.
        erro = giroscopio.angle() - 0

        # Atualiza os termos integral e derivativo.
        # Updates the integral and derivative terms.
        integral += erro
        derivativo = erro - last_error

        # Combina os termos PID; com KI e KD iguais a zero, só KP contribui atualmente.
        # Combines the PID terms; with KI and KD set to zero, only KP currently contributes.
        correcao = erro * KP + integral * KI + derivativo * KD

        # Ajusta a velocidade de cada motor para corrigir o rumo.
        # Adjusts each motor speed to correct the heading.
        # velocidade_frente é fornecida quando a função é chamada; a correção é
        # aplicada com sinais opostos aos motores.
        # velocidade_frente is supplied when the function is called; correction is
        # applied with opposite signs to the motors.
        motor_esquerdo.run(velocidade_frente + correcao)
        motor_direito.run(velocidade_frente - correcao)

        # Guarda o erro atual para o próximo cálculo derivativo.
        # Saves the current error for the next derivative calculation.
        last_error = erro
        wait(10)

    # Freia os motores ao atingir a distância.
    # Brakes the motors when the distance is reached.
    motor_esquerdo.stop(Stop.BRAKE)
    motor_direito.stop(Stop.BRAKE)


def andar_tras_centimetros(centimetros, velocidade_tras):
    """
    Move o robô para trás pela distância informada em centímetros.
    Drive the robot backward by the specified distance in centimeters.
    """
    # Zera os encoders dos motores e o ângulo do giroscópio antes do movimento.
    # Resets the motor encoders and gyroscope angle before moving.
    motor_esquerdo.reset_angle(0)
    motor_direito.reset_angle(0)
    giroscopio.reset_angle(0)

    # Converte a distância em centímetros para graus de rotação do motor.
    # Converts the distance in centimeters to motor rotation degrees.
    alvo = (centimetros * 360) / (8.8 * 3.14)

    # Inicializa a referência angular, o acumulador integral e o erro anterior.
    # Initializes the heading reference, integral accumulator, and previous error.
    target = 0
    integral = 0
    last_error = 0

    # Usa o encoder do motor esquerdo para decidir quando a distância foi percorrida.
    # Uses the left motor encoder to determine when the target distance has been reached.
    while abs(motor_direito.angle()) < abs(alvo):
        # Mede o desvio do robô em relação ao ângulo zero.
        # Measures the robot's heading deviation from zero degrees.
        erro = giroscopio.angle() - target

        # Acumula o erro; target permanece em zero porque a linha que o alteraria está comentada.
        # Accumulates the error; target stays at zero because the line that would change it is commented out.
        integral += erro
        #target = integral + erro
        derivativo = erro - last_error

        # Calcula a correção usando P, I e D; como KI e KD valem zero, somente P afeta o resultado.
        # Calculates correction using P, I, and D; since KI and KD are zero, only P affects the result.
        correcao_tras = erro * KP + integral * KI + derivativo * KD

        # Comanda velocidades negativas para recuar e aplica a correção com sinais opostos.
        # Commands negative speeds to reverse and applies correction with opposite signs.
        motor_esquerdo.run(-velocidade_tras + correcao_tras)
        motor_direito.run(-velocidade_tras - correcao_tras)

        # Guarda o erro atual para o próximo cálculo derivativo.
        # Saves the current error for the next derivative calculation.
        last_error = erro
        wait(10)

    # Freia os motores ao atingir a distância.
    # Brakes the motors when the distance is reached.
    motor_esquerdo.stop(Stop.BRAKE)
    motor_direito.stop(Stop.BRAKE)


def descer_garra(rotacao=0, esperar=True):
    """
    Move a garra para baixo usando o motor D pelo número de rotações indicado.
    Moves the gripper downward using motor D for the specified number of rotations.
    """
    motor_garra_desce_sobe = Motor(Port.D)
    if motor_garra_desce_sobe is None:
        print("Motor da garra subir/descer não está conectado. Não é possível descer a garra.")
        return

    angulo = -rotacao * 360
    velocidade = motor_garra_desce_sobe.control.limits()[0] * 0.50

    motor_garra_desce_sobe.run_angle(velocidade, angulo, wait=esperar)


def subir_garra(rotacao= 0, esperar=True):
    """
    Move a garra para cima usando o motor D pelo número de rotações indicado.
    Moves the gripper upward using motor D for the specified number of rotations.
    """
    motor_garra_desce_sobe = Motor(Port.D)
    if motor_garra_desce_sobe is None:
        print("Motor da garra subir/descer não está conectado. Não é possível subir a garra.")
        return

    # Converte as rotações em graus; o sinal define o sentido conforme a montagem.
    # Converts rotations to degrees; the sign determines direction based on the setup.
    angulo = rotacao * 360
    velocidade = motor_garra_desce_sobe.control.limits()[0] * 0.50

    motor_garra_desce_sobe.run_angle(velocidade, angulo, wait=esperar)

def abrir_garra(rotacao=0, esperar=True):
    """
    Abre a garra usando o motor A pelo número de rotações indicado.
    Opens the gripper using motor A for the specified number of rotations.
    """
    motor_garra_abre_fecha = Motor(Port.A)
    if motor_garra_abre_fecha is None:
        print("Motor da garra abrir/fechar não está conectado. Não é possível abrir a garra.")
        return

    angulo = rotacao * 360
    velocidade = motor_garra_abre_fecha.control.limits()[0] * 0.50

    motor_garra_abre_fecha.run_angle(velocidade, angulo, wait=esperar)

def fechar_garra(rotacao=0, esperar=True):
    """
    Fecha a garra usando o motor A pelo número de rotações indicado.
    Closes the gripper using motor A for the specified number of rotations.
    """
    motor_garra_abre_fecha = Motor(Port.A)
    if motor_garra_abre_fecha is None:
        print("Motor da garra abrir/fechar não está conectado. Não é possível fechar a garra.")
        return

    # Converte rotações em graus e usa sinal negativo para inverter o sentido.
    # Converts rotations to degrees and uses a negative sign to reverse direction.
    angulo = -rotacao * 360
    velocidade = motor_garra_abre_fecha.control.limits()[0] * 0.50

    motor_garra_abre_fecha.run_angle(velocidade, angulo, wait=esperar)

def andar_frente_robo2(centimetros, velocidade_frente):
    """
    Move o robô para frente pela distância informada em centímetros.
    Drive the robot forward by the specified distance in centimeters.
    """
    # Zera os encoders dos motores e o ângulo do giroscópio antes do movimento.
    # Resets the motor encoders and gyroscope angle before moving.
    motor_esquerdo.reset_angle(0)
    motor_direito.reset_angle(0)
    giroscopio.reset_angle(0)

    # Converte a distância em centímetros para graus de rotação do motor.
    # Converts the distance in centimeters to motor rotation degrees.
    # A fórmula usa o diâmetro de roda de 8,8 cm e pi aproximado como 3.14.
    # The formula uses an 8.8 cm wheel diameter and an approximate value of pi (3.14).
    alvo = centimetros * 360 / 8.8 / 3.14

    # Inicializa o acumulador integral e o erro anterior usados na correção.
    # Initializes the integral accumulator and previous error used for correction.
    integral = 0
    last_error = 0

    # Usa o encoder do motor esquerdo para decidir quando a distância foi percorrida.
    # Uses the left motor encoder to determine when the target distance has been reached.
    while abs(motor_esquerdo.angle()) < abs(alvo):
        # Mede o desvio do robô em relação ao ângulo zero.
        # Measures the robot's heading deviation from zero degrees.
        erro = giroscopio.angle() - 0

        # Atualiza os termos integral e derivativo.
        # Updates the integral and derivative terms.
        integral += erro
        derivativo = erro - last_error

        # Combina os termos PID; com KI e KD iguais a zero, só KP contribui atualmente.
        # Combines the PID terms; with KI and KD set to zero, only KP currently contributes.
        correcao = erro * KP_ROBO2 + integral * KI + derivativo * KD

        # Ajusta a velocidade de cada motor para corrigir o rumo.
        # Adjusts each motor speed to correct the heading.
        # velocidade_frente é fornecida ao chamar a função; a correção é aplicada
        # com sinais opostos nos motores B e C.
        # velocidade_frente is supplied when calling the function; correction is
        # applied with opposite signs to motors B and C.
        motor_esquerdo.run(velocidade_frente - correcao)
        motor_direito.run(velocidade_frente + correcao)

        # Guarda o erro atual para o próximo cálculo derivativo.
        # Saves the current error for the next derivative calculation.
        last_error = erro
        wait(10)

    # Freia os motores ao atingir a distância.
    # Brakes the motors when the distance is reached.
    motor_esquerdo.stop(Stop.BRAKE)
    motor_direito.stop(Stop.BRAKE)


def andar_tras_robo2(centimetros, velocidade_tras):
    """
    Move o robô para trás pela distância informada em centímetros.
    Drive the robot backward by the specified distance in centimeters.
    """
    # Zera os encoders dos motores e o ângulo do giroscópio antes do movimento.
    # Resets the motor encoders and gyroscope angle before moving.
    motor_esquerdo.reset_angle(0)
    motor_direito.reset_angle(0)
    giroscopio.reset_angle(0)

    # Converte a distância em centímetros para graus de rotação do motor.
    # Converts the distance in centimeters to motor rotation degrees.
    # A fórmula usa o diâmetro de roda de 8,8 cm e pi aproximado como 3.14.
    # The formula uses an 8.8 cm wheel diameter and an approximate value of pi (3.14).
    alvo = centimetros * 360 / 8.8 / 3.14

    # Inicializa o acumulador integral e o erro anterior usados na correção.
    # Initializes the integral accumulator and previous error used for correction.
    integral = 0
    last_error = 0

    # Usa o encoder do motor esquerdo para decidir quando a distância foi percorrida.
    # Uses the left motor encoder to determine when the target distance has been reached.
    while abs(motor_esquerdo.angle()) < abs(alvo):
        # Mede o desvio do robô em relação ao ângulo zero.
        # Measures the robot's heading deviation from zero degrees.
        erro = giroscopio.angle() - 0

        # Atualiza os termos integral e derivativo.
        # Updates the integral and derivative terms.
        integral += erro
        derivativo = erro - last_error

        # Combina os termos PID; com KI e KD iguais a zero, só KP contribui atualmente.
        # Combines the PID terms; with KI and KD set to zero, only KP currently contributes.
        correcao = erro * KP_ROBO2 + integral * KI + derivativo * KD

        # Ajusta a velocidade de cada motor para corrigir o rumo.
        # Adjusts each motor speed to correct the heading.
        # velocidade_frente é fornecida ao chamar a função; a correção é aplicada
        # com sinais opostos nos motores B e C.
        # velocidade_frente is supplied when calling the function; correction is
        # applied with opposite signs to motors B and C.
        motor_esquerdo.run(-velocidade_tras - correcao)
        motor_direito.run(-velocidade_tras + correcao)

        # Guarda o erro atual para o próximo cálculo derivativo.
        # Saves the current error for the next derivative calculation.
        last_error = erro
        wait(10)

    # Freia os motores ao atingir a distância.
    # Brakes the motors when the distance is reached.
    motor_esquerdo.stop(Stop.BRAKE)
    motor_direito.stop(Stop.BRAKE)


# Exibe o tempo decorrido desde a criação do cronômetro; StopWatch.time() retorna milissegundos.
# Displays elapsed time since the stopwatch was created; StopWatch.time() returns milliseconds.
print("Inicialização concluída:", cronometro.time(), "seg")

# A sequência ativa começa abaixo, quando o arquivo é iniciado.
# The active sequence starts below when this file starts.

# Missão carro
# Car mission 
def missao_carro():
    andar_frente_centimetros(73, 350)
    andar_tras_centimetros(64,500)
    wait(5000)

# Missão abaixar rampa
# Lower ramp mission
def missao_abaixar_rampa():
    andar_tras_centimetros(66, 400)
    curva_esquerda(2)
    andar_tras_centimetros(84, 400)
    curva_direita(83)
    andar_tras_centimetros(18, 300)
    fechar_garra(1.2)
    descer_garra(1.5)
    andar_frente_centimetros(17, 200)
    abrir_garra(1.2)
    subir_garra(0.5)
    andar_frente_centimetros(19, 200)
    subir_garra(1)

# Missão ajuste geométrico
# Geometric adjustment mission 
  # Quadrado
def missao_ajuste_geometrico():
    andar_tras_centimetros(8, 250)
    descer_garra(2.3)
    fechar_garra(1.3)
    subir_garra(2)
    andar_tras_centimetros(17, 250)
    descer_garra(2.1)
    abrir_garra(2.3)
    curva_esquerda(15)
    subir_garra(2.6)
    wait(100)
    curva_direita(17)
  # Hexágono
    andar_frente_centimetros(13, 300)
    curva_esquerda(78)
    descer_garra(2.7)
    fechar_garra(2.4)
    subir_garra(2.7)
    curva_direita(64)
    wait(100)
    andar_tras_centimetros(24, 300)
    descer_garra(2.5)
    abrir_garra(1.6)
    curva_direita(8)
    subir_garra(2.5)
    wait(100)
    curva_esquerda(8)
  # Triângulo
    andar_frente_centimetros(24, 300)
    curva_esquerda(45)
    andar_tras_centimetros(4, 200)
    descer_garra(2.5)
    fechar_garra(2.5)
    subir_garra(2.5)
    andar_frente_centimetros(6, 200)
    curva_direita(36)
    andar_tras_centimetros(25, 300)
    descer_garra(2.5)
    abrir_garra(2.7)
    subir_garra(2.5)

# Missão de subir a rampa.
# Ramp climbing mission.
def missao_subir_rampa():
    andar_tras_robo2(230, 700)
    curva_esquerda(90)
    wait(100)
    andar_tras_robo2(30, 500)
    curva_direita(83)
    wait(100)
    andar_tras_robo2(46,450)
    curva_direita(97)
    wait(100)
    andar_tras_robo2(17, 700)
    for _ in range(5):
        velocidade_b = motor_esquerdo.control.limits()[0] * 0.20
        motor_esquerdo.run_angle(velocidade_b, -120)
        velocidade_c = motor_direito.control.limits()[0] * 0.20
        motor_direito.run_angle(velocidade_c, -120)

while True:
    print("Cima: subir rampa")
    print("Direito: ajuste geometrico")
    print("Baixo: abaixar rampa")
    print("Centro: missao carro")

    while True:
        botoes = ev3.buttons.pressed()

        if Button.UP in botoes:
            missao_subir_rampa()
            break
        elif Button.RIGHT in botoes:
            missao_ajuste_geometrico()
            break
        elif Button.DOWN in botoes:
            missao_abaixar_rampa()
            break
        elif Button.CENTER in botoes:
            missao_carro()
            break

        wait(50)

    while ev3.buttons.pressed():
        wait(50)