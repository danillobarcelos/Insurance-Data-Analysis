# PRISM INSURANCE PVT. LTD.
Projeto em Power BI com análises sobre apólices de seguro de Viagem, Saúde, Automóveis, Vida e de Casa. 
Os dados foram obtidos através do Bootcamp "Complete Data Analyst Bootcamp From Basics To Advanced" da Udemy. 

O Dashboard apresenta uma página inicial com possibilidade de filtrar os dados por Gênero, número de Solicitação de Pedido, ID do cliente. Além disso, há uma segunda página onde foi possível entender e aplicar o conceito de Drill Through. 
Os dados foram conectados ao Power BI atráves do Banco de Dados Microsoft SQL Server.

Uma terceira página foi adicionada com uma nova tabela no formato xlsx. Essa tabela contém algumas avaliações do serviço prestado pela empresa. Usando Python, foi criado um script que lê a tabela e classifica o Feedback de cada cliente de forma númerica, proporcionando um Score do Sentimento do Cliente. Foram usados a biblioteca Pandas, VaderSentiment e Openpyxl.

Além de publicado, foi também trabalhado as funcionalidades de conexão do Banco de Dados com o serviço do Power BI e de agendamento de atualizações. Foi possível também criar e gerenciar funções dentro do Dashboard, permitindo visualizações filtradas para diferentes publicos. 

## Dashboard publicado
[Ver no Power BI](https://app.powerbi.com/groups/21dea8c1-418b-4c8f-b4a5-93adef3f27c5/reports/a2e56b1a-9364-4498-91b2-d92b8392e2ce?ctid=f310b526-e195-4805-a55e-67e28f2fefdb&pbi_source=linkShare&bookmarkGuid=57799e62-7961-4e9d-b11d-83156af44b51)

## Como funciona
O Dashboard é inteiramente interativo, de acordo com os filtros aplicados e os dados filtrados. 
O código em Python lê a planilha Excel com colunas "Customer Name" e "Feedback", calcula um score de sentimento (VADER) normalizado entre 0 e 1 e posteriormente exporta o resultado em Excel, pronto para consumo no Power BI.

## Tecnologias
- Python (pandas, openpyxl, vaderSentiment)
- Power BI
- SQL Server

## Como rodar o script Python
```bash
pip install pandas openpyxl vaderSentiment
python sentiment_analysis.py
```# Insurance-Data-Analysis
