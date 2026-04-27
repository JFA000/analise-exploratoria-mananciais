# Mananciais - Graficos 
Este repositório possui scripts para preparação de uma base de dados sobre mananciais de abastecimento público na Região Metropolitana de São Paulo e para geração gráficos e tabelas relevantes para visualização e análise de informações sobre o mesmo.

## Utilização
O programa possui duas partes principais: preparação do conjunto de dados (setup) e a geração de gráficos e tabelas. Para usar o programa primeiro execute o arquivo `setup_r.py` em um compilador que foi executado como Administrador (caso contrario ele não conseguirá baixar os arquivos) e selecione o servidor mais próximo para que a base de dados atualizada seja baixada corretamente.

Após o download da base, você pode executar o arquivo `mananciais.ipynb` para a criação dos gráficos e tabelas.

## Imagens:

### Linhas:
![Linhas](Imagens/Linhas.png)

### Barras:
![Barras](Imagens/Barras.png)

### Boxspot:
![Boxplot](Imagens/Boxplot.png)

### Dispersão:
![Dispersão](Imagens/Dispersão.png)

### Histograma:
![Histograma](Imagens/Histograma.png)

## Créditos:
Essa analise foi desenvolvida por [Jonatas Fernandes Andrade](https://github.com/JFA000) e [Gabriel Medina da Assunção](https://github.com/Gabs4841)

Este trabalho utiliza o conjunto de dados do Pacote Mananciais, disponibilizado por:

Beatriz Milz. (2020). beatrizmilz/mananciais: Mananciais 1.0 (1.0). Zenodo. https://doi.org/10.5281/zenodo.4319745. 

Agradecimentos especiais a [Beatriz Milz](https://github.com/beatrizmilz) e a Sabesp por disponibilizarem esses dados.
A lógica de extração de dados deste repositório é licenciada sob a Licença MIT (Copyright (c) 2020 Beatriz Milz).