import pandas as pd

url = "https://raw.githubusercontent.com/datasciencedojo/datasets/master/WorldDBTables/CountryTable.csv"
df = pd.read_csv(url)


df["population"] = pd.to_numeric(df["population"], errors="coerce")
df["life_expectancy"] = pd.to_numeric(df["life_expectancy"], errors="coerce")

# Qual a população de cada continente?
populacao_continente = df.groupby("continent")["population"].sum().reset_index()
print(populacao_continente)

# Quais são os 10 países mais populosos?
top_10_paises_populosos = df.nlargest(10, "population")[["name", "population"]]
print(top_10_paises_populosos)

# Quais são os 10 países com maior expectativa de vida?
top_10_paises_expectativa_vida = df.nlargest(10, "life_expectancy")[["name", "life_expectancy"]]
print(top_10_paises_expectativa_vida)

# Qual a média de expectativa de vida
media_expectativa_vida = df["life_expectancy"].mean()
print(f"Média de Expectativa de Vida: {media_expectativa_vida}")


url_city = "https://raw.githubusercontent.com/datasciencedojo/datasets/master/WorldDBTables/CityTable.csv"
df_city = pd.read_csv(url_city)

# Média de habitantes por país
media_habitantes_pais = df_city.groupby("country_code")["population"].mean().reset_index()
print(media_habitantes_pais)

# 10 cidades mais populosas
top_10_cidades = df_city.nlargest(10, "population")[["name", "population", "country_code"]]
print(top_10_cidades)
