import requests
import json
import mysql.connector

def consultar_cep(cep):
    url = f"https://viacep.com.br/ws/{cep}/json/"
    resp = requests.get(url)
    data = resp.json()

    if "erro" in data:
        print("o cep nãp foi encontrado. Tente novamente")
        return None

    dados_filtrados = {
        "cep": data.get("cep"),
        "logradouro": data.get("logradouro"),
        "bairro": data.get("bairro"),
        "localidade": data.get("localidade"),
        "uf": data.get("uf")
    }

    return dados_filtrados

def salvar_json(dados):
    try:
        with open("enderecos.json", "a", encoding="utf-8") as f:
            json.dump(dados, f, ensure_ascii=False)
            f.write("\n")
        print(" Dados salvos em enderecos.json")
    except Exception as e:
        print("Erro ao salvar JSON:", e)


def salvar_mysql(dados):
    try:
        conexao = mysql.connector.connect(
            host="localhost",
            user="root",
            password="Jv0602fs@",
            database="enderecos_db"
        )

        cursor = conexao.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS ceps (
                id INT AUTO_INCREMENT PRIMARY KEY,
                cep VARCHAR(9),
                logradouro VARCHAR(200),
                bairro VARCHAR(200),
                localidade VARCHAR(200),
                uf VARCHAR(2)
            )
        """)

        sql = """
            INSERT INTO ceps (cep, logradouro, bairro, localidade, uf)
            VALUES (%s, %s, %s, %s, %s)
        """

        valores = (
            dados["cep"],
            dados["logradouro"],
            dados["bairro"],
            dados["localidade"],
            dados["uf"]
        )

        cursor.execute(sql, valores)
        conexao.commit()

        print(" Dados salvos no MySQL!")

        cursor.close()
        conexao.close()

    except Exception as e:
        print("Erro ao salvar no MySQL:", e)


cep = input("Digite um cep valido (só números): ").strip().replace("-", "")

if len(cep) == 8 and cep.isdigit():
    dados = consultar_cep(cep)

    if dados:
        print("\n Dados encontrados:")
        for k, v in dados.items():
            print(f"{k.capitalize()}: {v}")

        salvar_json(dados)
        salvar_mysql(dados)

else:
    print("cep inválido! Deve conter 8 números (sem traços).")
