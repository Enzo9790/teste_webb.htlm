import requests
from bs4 import BeautifulSoup
import pandas as pd

# URL da página
url = "https://gratuitos.netlify.app"

# Requisição HTTP
headers = {'User-Agent': 'Mozilla/5.0'}
resp = requests.get(url, headers=headers)

# Parser do HTML
soup = BeautifulSoup(resp.text, "html.parser")

# Localizando a tabela (primeira tabela da página)
tabela = soup.find("table")

# Extraindo cabeçalhos
cabecalhos = [th.text.strip() for th in tabela.find_all("th")]

# Extraindo linhas
linhas = []
for tr in tabela.find_all("tr")[1:]:  # pula o header
    colunas = [td.text.strip() for td in tr.find_all("td")]
    if colunas:
        linhas.append(colunas)

# Criando DataFrame
df = pd.DataFrame(linhas, columns=cabecalhos)

print(df)

"https://gratuitos.netlify.app"
