import requests

print("Programa identificar a que região um DDD pertence")
print()

ddd = input("Informe o DDD desejado (ex: 55): ")

with requests.get(f"https://pt.wikipedia.org/wiki/DDD") as r:
    try:
        r.raise_for_status()
        dados = r.json()

        if "erro" in dados:
            print("DDD inválido")
            exit(1)

        uf = dados["uf"]

        print(f"O DDD {ddd} pertence ao estado {uf}")
    except requests.exceptions.HTTPError:
        print("DDD inválido")
        exit(1)