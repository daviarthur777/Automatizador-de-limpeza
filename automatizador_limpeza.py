import subprocess
import ctypes
import sys
import os


def verificar_admin():
    try:
        is_admin = (ctypes.windll.shell32.IsUserAnAdmin() != 0)
    except:
        is_admin = False
    return is_admin

def pedir_permissao():
    if not verificar_admin():
        print("Este programa precisa ser executado como administrador.")
        resposta = input("Deseja reiniciar o programa com permissao de administrador? (s/n): ")
        if resposta.lower() == "s":
            caminho_script = os.path.abspath(__file__)
            ctypes.windll.shell32.ShellExecuteW(
                None,
                "runas",
                sys.executable,
                f'"{caminho_script}"',
                None,
                1
            )
            sys.exit()
        else:
            print("Encerrando o programa...")
            sys.exit()

pedir_permissao()

def limpar_temp():
    print("Entrou na funcao de limpeza de arquivos temporarios")
    subprocess.run("del /q/f/s %TEMP%\\*", shell=True)

def limpeza_de_disco():
    print("Entrou na funcao de limpeza de disco")
    subprocess.run("cleanmgr /sagerun:1", shell=True)

def Desativar_hibernacao():
    if verificar_admin():
       print("Entrou na funcao de desativar hibernacao")
       subprocess.run("powercfg -h off", shell=True)
    else:
        print("Este programa precisa ser executado como administrador.")

def Otimizacao_de_disco():
    if verificar_admin():
       print("Entrou na funcao de otimizacao de disco")
       subprocess.run("defrag C: /O", shell=True)
    else:
        print("Este programa precisa ser executado como administrador.")

while True:
    print("Escolha uma opcao:")
    print("1. Limpar arquivos temporarios")
    print("2. Limpeza de disco")
    print("3. Desativar hibernacao")
    print("4. Otimizacao de disco")

    opcao = int(input("Digite a opcao desejada: "))

    if opcao in [1, 2, 3, 4]:
        if opcao == 1:
            limpar_temp()
        elif opcao == 2:
            limpeza_de_disco()
        elif opcao == 3:
            Desativar_hibernacao()
        elif opcao == 4:
            Otimizacao_de_disco()
    else:
        print("Opcao invalida.")

    continuar = input("Deseja continuar a operacao? (s/n): ")
    if continuar == "n":
        print("Encerrando o programa...")
        break