import csv
import requests
from bs4 import BeautifulSoup

url = "http://books.toscrape.com/"
resposta = requests.get(url)

if resposta.status_code != 200:
    print(f"Erro ao acessar o site! Código: {resposta.status_code}")
    exit()
else:
    print("Conexão bem-sucedida!")

    soup = BeautifulSoup(resposta.text, "html.parser")

    print(soup.title)


livros_html = soup.find_all("article", class_="product_pod")

print(len(livros_html))

dados_extraidos = []

for livro in livros_html:
    titulo = livro.find("h3").find("a")["title"]
    preco = livro.find("p", class_="price_color").text

    livro_dict = {
        "titulo": titulo,
        "preco": preco
    }

    dados_extraidos.append(livro_dict)

print(dados_extraidos)

with open("relatorio_livros.csv", "w", newline="", encoding="utf-8") as arquivo:
    gravador = csv.DictWriter(arquivo, fieldnames=["titulo", "preco"])
    
    gravador.writeheader()
    gravador.writerows(dados_extraidos)

print("Relatório CSV gerado com sucesso!")