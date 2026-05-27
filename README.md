# Servidor Minecraft Teknoria (NeoForge 1.21.1 Híbrido)

Este repositório contém os arquivos essenciais para configurar e executar um servidor Minecraft 1.21.1 utilizando o **Arclight**, uma implementação híbrida que permite o uso de mods (NeoForge) e plugins (Bukkit/Spigot/Paper) simultaneamente.

## Conteúdo do Repositório

- `server/`: Contém o núcleo do servidor, arquivos de configuração e scripts de inicialização.
  - `server/server.jar`: O arquivo executável do servidor Arclight.
  - `server/eula.txt`: Arquivo de aceitação da EULA do Minecraft (já configurado para `eula=true`).
  - `server/server.properties`: Arquivo de configuração principal do servidor. **Configurado para `server-ip=0.0.0.0` para compatibilidade com ambientes de contêiner como o GitHub Codespaces.**
  - `server/start.bat`: Script de inicialização para sistemas Windows.
  - `server/start.sh`: Script de inicialização para sistemas Linux.
  - `server/mods/`: Diretório onde você deve colocar seus arquivos `.jar` de **mods** NeoForge.
  - `server/plugins/`: Diretório onde você deve colocar seus arquivos `.jar` de **plugins** Bukkit/Spigot/Paper.
- `.devcontainer/`: Contém a configuração para o GitHub Codespaces.
  - `devcontainer.json`: Define o ambiente do Codespaces, incluindo a versão do Java (Java 21) e a exposição da porta 25565.

## Requisitos

Para executar este servidor, você precisará ter o **Java 17 ou superior** instalado em sua máquina. O ambiente do GitHub Codespaces já vem configurado com Java 21.

## Configuração e Inicialização do Servidor

Siga os passos abaixo para configurar e iniciar seu servidor:

1.  **Clone o Repositório:**
    Se você ainda não o fez, clone este repositório para sua máquina local:
    ```bash
    git clone https://github.com/Eduardo43345/Teknoria.git
    cd Teknoria
    ```

2.  **Ajustar a RAM (Memória RAM):**
    Os scripts de inicialização (`start.bat` e `start.sh`) estão configurados por padrão para usar 4GB de RAM (`-Xmx4G`) como máximo e 2GB (`-Xms2G`) como mínimo. Você pode ajustar esses valores de acordo com a quantidade de RAM disponível em sua máquina e a necessidade do seu servidor.

    -   **Para Windows (`start.bat`):**
        Abra o arquivo `start.bat` com um editor de texto (como o Bloco de Notas) e modifique a linha:
        ```batch
        java -Xmx4G -Xms2G -jar server.jar nogui
        ```
        Altere `4G` para a quantidade máxima de RAM que deseja alocar (ex: `8G` para 8GB) e `2G` para a quantidade mínima (ex: `4G` para 4GB).

    -   **Para Linux (`start.sh`):**
        Abra o arquivo `start.sh` com um editor de texto (como o `nano` ou `vi`) e modifique a linha:
        ```bash
        java -Xmx4G -Xms2G -jar server.jar nogui
        ```
        Altere `4G` e `2G` da mesma forma que no Windows.

3.  **Onde Colocar Mods e Plugins:**
    -   **Mods NeoForge:** Coloque todos os arquivos `.jar` dos seus mods NeoForge dentro da pasta `server/mods/`.
    -   **Plugins Bukkit/Spigot/Paper:** Coloque todos os arquivos `.jar` dos seus plugins dentro da pasta `server/plugins/`.

4.  **Permissões (Apenas Linux e Codespaces):**
    No Linux (incluindo Codespaces), você precisará dar permissão de execução ao script `start.sh`:
    ```bash
    chmod +x server/start.sh
    ```
    **No Codespaces, esta etapa é executada automaticamente pelo `devcontainer.json` após a criação do ambiente.**

5.  **Iniciar o Servidor:**
    -   **No Windows:** Dê um duplo clique no arquivo `start.bat` dentro da pasta `server/`.
    -   **No Linux (Terminal):** Abra um terminal, navegue até a pasta `server/` e execute o script:
        ```bash
        cd server/
        ./start.sh
        ```
    -   **No GitHub Codespaces:**
        1.  Abra o repositório no Codespaces.
        2.  O ambiente será configurado automaticamente (incluindo Java 21 e permissões).
        3.  Abra o terminal no Codespaces (Terminal -> New Terminal).
        4.  Navegue até a pasta do servidor: `cd server/`
        5.  Inicie o servidor: `./start.sh`
        6.  O Codespaces detectará automaticamente a porta `25565` e perguntará se você deseja encaminhá-la. **Confirme o encaminhamento da porta.**

    A primeira inicialização pode demorar um pouco, pois o servidor irá gerar os arquivos de mundo e outras configurações.

## Configuração de IP (`Teknoria.com.br`)

O arquivo `server.properties` foi ajustado para `server-ip=0.0.0.0` para garantir a compatibilidade com ambientes de contêiner como o GitHub Codespaces. Isso permite que o servidor escute em todas as interfaces de rede disponíveis.

Para que outros jogadores possam se conectar usando o domínio `Teknoria.com.br`, você precisará:

1.  **Ter um Domínio Registrado:** Certifique-se de que `Teknoria.com.br` é um domínio que você possui.
2.  **Configurar o DNS:** No painel de controle do seu provedor de domínio (onde você registrou `Teknoria.com.br`), crie um registro `A` (ou `AAAA` para IPv6) que aponte `Teknoria.com.br` para o **endereço IP público da máquina onde o servidor Minecraft está sendo executado**.
3.  **Redirecionamento de Portas (NAT) / Encaminhamento de Portas do Codespaces:**
    -   **Se estiver executando localmente:** Se o seu servidor estiver atrás de um roteador (na maioria dos casos de uso doméstico), você precisará configurar o redirecionamento de portas (Port Forwarding) no seu roteador. A porta padrão do Minecraft é `25565` (TCP). Você precisará redirecionar as conexões externas na porta `25565` para o endereço IP interno da sua máquina que está executando o servidor.
    -   **Se estiver executando no GitHub Codespaces:** O Codespaces fará o encaminhamento da porta `25565` automaticamente. Ele fornecerá uma URL pública temporária que você pode usar para se conectar ao servidor. Você precisará então configurar seu DNS para apontar `Teknoria.com.br` para essa URL ou IP público fornecido pelo Codespaces (se disponível e estático, o que geralmente não é o caso para URLs temporárias).

**Importante:** O IP configurado no `server.properties` é apenas para o servidor saber qual interface usar. A conexão externa depende da configuração de DNS e rede (roteador ou encaminhamento de portas do Codespaces). Para o Codespaces, você usará a URL de encaminhamento de porta que ele gera.
