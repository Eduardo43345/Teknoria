import subprocess
import os

# Configurações de RAM (ajuste conforme necessário)
MIN_RAM = "2G"  # Mínimo de RAM (ex: 2G para 2GB)
MAX_RAM = "4G"  # Máximo de RAM (ex: 4G para 4GB)

# Caminho para o arquivo JAR do servidor
SERVER_JAR = "server.jar"

def start_server():
    print("Iniciando o servidor Minecraft...")
    command = [
        "java",
        f"-Xmx{MAX_RAM}",
        f"-Xms{MIN_RAM}",
        "-jar",
        SERVER_JAR,
        "nogui"
    ]
    
    # Executa o comando Java
    try:
        # Muda o diretório de trabalho para 'server/'
        os.chdir(os.path.dirname(os.path.abspath(__file__)))
        process = subprocess.run(command, check=True, text=True, capture_output=True)
        print("Servidor iniciado com sucesso!")
        print("Saída do servidor:")
        print(process.stdout)
        if process.stderr:
            print("Erros do servidor:")
            print(process.stderr)
    except FileNotFoundError:
        print("Erro: Java não encontrado. Certifique-se de que o Java está instalado e configurado no PATH.")
    except subprocess.CalledProcessError as e:
        print(f"Erro ao iniciar o servidor: {e}")
        print("Saída padrão:", e.stdout)
        print("Saída de erro:", e.stderr)
    except Exception as e:
        print(f"Ocorreu um erro inesperado: {e}")

if __name__ == "__main__":
    start_server()
