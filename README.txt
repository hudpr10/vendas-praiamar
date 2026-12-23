Rede Praiamar · pasta de treino do módulo 1 (terminal)

A Rede Praiamar é uma rede fictícia de supermercados do Nordeste (Recife, Natal, João Pessoa e Caruaru). No curso,
você é analista de dados júnior recém-chegado(a) ao time e, no módulo 1, usa o terminal para inspecionar arquivos,
montar pastas de projeto e rodar scripts. Esta pasta tem os mesmos arquivos que o terminal simulado prepara em cada
missão, para você repetir tudo no seu computador.

O que tem aqui
- treino/vendas.csv (40 vendas): id, data, loja, produto, qtd, valor. É o CSV das aulas 1.4 (head, tail, grep, cut, sort, uniq, wc).
- treino/Downloads/vendas_2026.csv: o arquivo "dos Downloads do Windows" da aula 1.2.
- treino/bagunca/: a pasta desorganizada da missão 1.3.3 (arquivos vazios, de propósito).
- treino/variaveis, treino/dotenv e treino/script: os carga.py das missões da aula 1.5 (variáveis de ambiente, .env e script .sh).
- roteiro-missoes-modulo-1.md: todos os enunciados com uma resposta possível.

Onde rodar os comandos
- Windows: no Ubuntu do WSL (wsl --install no PowerShell como administrador) ou no Git Bash, que vem com o Git.
- Mac: Terminal. Linux: qualquer terminal.
- Descompacte o zip, abra o terminal na pasta descompactada (cd caminho/da/pasta) e siga o roteiro.

Exercícios para conferir (respostas com este vendas.csv)
1. tail -n +2 vendas.csv | wc -l  dá 40.
2. Vendas de Natal com o cabeçalho (head -n 1 + grep Natal): 11 linhas no natal.csv (10 vendas).
3. tail -n +2 vendas.csv | cut -d, -f3 | sort | uniq -c  mostra: 10 Caruaru; 10 João Pessoa; 10 Natal; 10 Recife.
4. Some a coluna valor sem abrir o arquivo: tail -n +2 vendas.csv | awk -F, '{s += $6} END {printf "%.2f\n", s}'  dá 1998.00 (R$ 1.998,00).
5. Crie o rodar.sh da missão 1.5.3, dê chmod +x e rode com ./rodar.sh. Depois agende no cron (crontab -e) para rodar todo dia às 6h.
