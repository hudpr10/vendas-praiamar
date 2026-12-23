# Missões do módulo 1 · Terminal e Linux essencial

Os mesmos enunciados do simulador. No seu computador, entre na pasta indicada antes de começar.

## Aula 1.1 · Por que dados exige terminal · missão 1
Pasta: treino

Descubra em que pasta você está com `pwd` e depois veja o que tem nela com `ls`. Por fim, mostre uma mensagem com `echo "Pronto para os dados"`.

Uma resposta possível:
```bash
pwd
ls
echo "Pronto para os dados"
```

## Aula 1.2 · Terminal no Windows: PowerShell e WSL · missão 1
(começa no PowerShell do Windows)
Pasta: treino (o vendas_2026.csv dos Downloads está em treino/Downloads)

Você está no PowerShell. Entre no Ubuntu com `wsl`, crie a pasta `dados` na sua pasta pessoal do Linux e copie para ela o arquivo `vendas_2026.csv` que está nos Downloads do Windows (`/mnt/c/Users/aluno/Downloads`).

Uma resposta possível:
```bash
wsl
mkdir dados
cp /mnt/c/Users/aluno/Downloads/vendas_2026.csv dados/
ls dados
```

## Aula 1.3 · Navegação e arquivos · missão 1
Pasta: treino

Crie a pasta `dados` e, dentro dela, um arquivo vazio chamado `vendas.csv`.

Uma resposta possível:
```bash
mkdir dados
touch dados/vendas.csv
ls dados
```

## Aula 1.3 · Navegação e arquivos · missão 2
Pasta: treino

Monte a estrutura de um projeto de dados: a pasta `projeto` com as subpastas `dados/brutos`, `dados/tratados`, `notebooks` e `src`. Dica: `mkdir -p` cria várias de uma vez.

Uma resposta possível:
```bash
mkdir -p projeto/dados/brutos projeto/dados/tratados projeto/notebooks projeto/src
ls projeto
```

## Aula 1.3 · Navegação e arquivos · missão 3
Pasta: treino/bagunca
Antes, o simulador já rodou (rode você também): mkdir bagunca ; cd bagunca ; touch vendas_jan.csv vendas_fev.csv analise.ipynb rascunho.txt ; mkdir dados notebooks

A pasta `bagunca` está desorganizada. Dentro dela: mova os dois CSV para `dados`, mova o `analise.ipynb` para `notebooks` e apague o `rascunho.txt`. Você já começa dentro de `bagunca`.

Uma resposta possível:
```bash
mv vendas_jan.csv vendas_fev.csv dados/
mv analise.ipynb notebooks/
rm rascunho.txt
ls -R
```

## Aula 1.4 · Ler, buscar e encadear comandos · missão 1
Pasta: treino

Quantas vendas (sem contar o cabeçalho) existem em `vendas.csv`? Grave só esse número no arquivo `total.txt`, usando `tail`, `wc -l`, pipe e `>`.

Uma resposta possível:
```bash
tail -n +2 vendas.csv | wc -l > total.txt
cat total.txt
```

## Aula 1.4 · Ler, buscar e encadear comandos · missão 2
Pasta: treino

Crie o arquivo `natal.csv` com o cabeçalho de `vendas.csv` na primeira linha e, embaixo, só as vendas de Natal.

Uma resposta possível:
```bash
head -n 1 vendas.csv > natal.csv
grep Natal vendas.csv >> natal.csv
cat natal.csv
```

## Aula 1.4 · Ler, buscar e encadear comandos · missão 3
Pasta: treino

Grave em `por_loja.txt` a quantidade de vendas de cada loja (coluna 3), no formato de `uniq -c`. Lembre de pular o cabeçalho e de ordenar antes do `uniq`.

Uma resposta possível:
```bash
tail -n +2 vendas.csv | cut -d, -f3 | sort | uniq -c > por_loja.txt
cat por_loja.txt
```

## Aula 1.5 · Variáveis de ambiente e scripts · missão 1
Pasta: treino/variaveis

O `carga.py` quebra porque exige a variável `DB_USER` (rode e veja o erro). Crie a variável com o valor `analista` usando `export` e rode `python carga.py` de novo, agora com sucesso.

Uma resposta possível:
```bash
python carga.py
export DB_USER=analista
python carga.py
```

## Aula 1.5 · Variáveis de ambiente e scripts · missão 2
Pasta: treino/dotenv (antes: pip install python-dotenv)
Antes, o simulador já rodou (rode você também): pip install python-dotenv

Crie o arquivo `.env` com a linha `DB_PASSWORD=segredo123` (use `echo` e `>`) e rode `python carga.py`, que usa `load_dotenv()` para ler o arquivo.

Uma resposta possível:
```bash
echo "DB_PASSWORD=segredo123" > .env
cat .env
python carga.py
```

## Aula 1.5 · Variáveis de ambiente e scripts · missão 3
Pasta: treino/script

Crie o script `rodar.sh` com duas linhas: `mkdir -p saida` e `python carga.py`. Dê permissão de execução e rode com `./rodar.sh`. Use `echo` com `>` e `>>` para escrever as linhas.

Uma resposta possível:
```bash
echo "mkdir -p saida" > rodar.sh
echo "python carga.py" >> rodar.sh
chmod +x rodar.sh
./rodar.sh
ls
```

