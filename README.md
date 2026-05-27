# Servidor Minecraft Teknoria (NeoForge 1.21.1 Híbrido)

Este repositório contém os arquivos essenciais para configurar e executar um servidor Minecraft 1.21.1 utilizando o **Arclight**, uma implementação híbrida que permite o uso de mods (NeoForge) e plugins (Bukkit/Spigot/Paper) simultaneamente.

## Conteúdo do Repositório

- `server/`: Contém o núcleo do servidor, arquivos de configuração e scripts de inicialização.
  - `server/server.jar`: O arquivo executável do servidor Arclight.
  - `server/eula.txt`: Arquivo de aceitação da EULA do Minecraft (já configurado para `eula=true`).
  - `server/server.properties`: Arquivo de configuração principal do servidor, incluindo o IP `Teknoria.com.br`.
  - `server/start.bat`: Script de inicialização para sistemas Windows.
  - `server/start.sh`: Script de inicialização para sistemas Linux.
  - `server/mods/`: Diretório onde você deve colocar seus arquivos `.jar` de **mods** NeoForge.
  - `server/plugins/`: Diretório onde você deve colocar seus arquivos `.jar` de **plugins** Bukkit/Spigot/Paper.

## Requisitos

Para executar este servidor, você precisará ter o **Java 17 ou superior** instalado em sua máquina.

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

4.  **Permissões (Apenas Linux):**
    No Linux, você precisará dar permissão de execução ao script `start.sh`:
    ```bash
    chmod +x server/start.sh
    ```

5.  **Iniciar o Servidor:**
    -   **No Windows:** Dê um duplo clique no arquivo `start.bat` dentro da pasta `server/`.
    -   **No Linux:** Abra um terminal, navegue até a pasta `server/` e execute o script:
        ```bash
        cd server/
        ./start.sh
        ```

    A primeira inicialização pode demorar um pouco, pois o servidor irá gerar os arquivos de mundo e outras configurações.

## Configuração de IP (`Teknoria.com.br`)

O arquivo `server.properties` já está configurado com `server-ip=Teknoria.com.br`. No entanto, para que outros jogadores possam se conectar usando este domínio, você precisará:

1.  **Ter um Domínio Registrado:** Certifique-se de que `Teknoria.com.br` é um domínio que você possui.
2.  **Configurar o DNS:** No painel de controle do seu provedor de domínio (onde você registrou `Teknoria.com.br`), crie um registro `A` (ou `AAAA` para IPv6) que aponte `Teknoria.com.br` para o **endereço IP público da máquina onde o servidor Minecraft está sendo executado**.
3.  **Redirecionamento de Portas (NAT):** Se o seu servidor estiver atrás de um roteador (na maioria dos casos de uso doméstico), você precisará configurar o redirecionamento de portas (Port Forwarding) no seu roteador. A porta padrão do Minecraft é `25565` (TCP). Você precisará redirecionar as conexões externas na porta `25565` para o endereço IP interno da sua máquina que está executando o servidor.

**Importante:** O IP configurado no `server.properties` é apenas para o servidor saber qual interface usar. A conexão externa depende da configuração de DNS e rede (roteador).
