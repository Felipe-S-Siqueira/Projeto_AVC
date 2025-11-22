# Prevenção de AVC --- Guia Rápido

Este repositório reúne o pipeline de treinamento, a API de predição e
uma interface front-end simples para avaliar risco de AVC a partir de
dados clínicos.

## Estrutura do Projeto

### Dados e Modelo

-   **data/stroke_clean.csv** --- Dataset tratado utilizado no
    treinamento.
-   **models/stroke_model.pkl** --- Modelo salvo e carregado pela API.

### APIs

-   **API principal:** `src/api_avc.py`\
    Expõe o endpoint `/predict` e utiliza a função
    `prepare_input_dataframe` do módulo `preprocess.py`.\
    É a versão recomendada para uso.

-   **API alternativa/legada:** `src/app.py`

### Pipelines de Treinamento

-   **`src/train_pipeline.py`**\
    Pipeline com pré-processamento e RandomForest. Contém a função
    `main` para executar o treino do modelo.

-   **`src/stroke_pipeline.py`**\
    Pipeline alternativo usando SMOTE e XGBoost.

### Scripts Auxiliares

-   **run_api.sh** --- Inicia a API. Ajuste caminhos se necessário.\
-   **run_pipeline.sh** --- Executa o pipeline de treino.\
-   **docker/dockerfile** --- Configuração para gerar a imagem Docker.

### Interface Front-End

Arquivos estáticos disponíveis em: - Front/index.html -
Front/analise.html - Front/resultados.html

## Requisitos

    python >= 3.10
    pip install -r requirements.txt

Dependências adicionais (caso não estejam no arquivo de requisitos):

    pip install imblearn xgboost joblib
