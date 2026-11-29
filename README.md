# EduPrever

Aplicativo acadêmico desenvolvido com Python, Pandas e Streamlit para consultar indicadores do Censo Escolar 2024 no Rio Grande do Norte.

## Histórias implementadas

- **EU01 — Consulta e filtros:** ano, UF, município, rede, localização e etapa de ensino.
- **EU02 — Indicadores:** matrículas, escolas, turmas, vínculos docentes, gráficos, tabela e download CSV.

## Executar localmente

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Publicar no Streamlit Community Cloud

1. Crie um repositório no GitHub.
2. Envie todos os arquivos desta pasta, incluindo `data/escolas_rn_2024.csv`.
3. Acesse `share.streamlit.io` e conecte sua conta do GitHub.
4. Clique em **Create app**.
5. Selecione o repositório, a branch `main` e o arquivo `app.py`.
6. Clique em **Deploy**.

## Fonte e metodologia

Fonte: INEP, Microdados do Censo da Educação Básica 2024.
Recorte: escolas do RN em atividade (`TP_SITUACAO_FUNCIONAMENTO = 1`) e com matrícula de escolarização (`IN_ESCOLARIZACAO = 1`).

O indicador de docentes representa vínculos informados por escola e não pessoas distintas. A taxa de abandono não é calculada neste MVP porque não integra diretamente a base estatística utilizada.
