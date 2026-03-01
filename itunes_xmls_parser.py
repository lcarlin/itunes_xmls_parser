import plistlib
import pandas as pd
import sqlite3
from pathlib import Path
from collections import defaultdict
import csv

def biblioteca_para_dataframe(xml_path):
    xml_path = Path(xml_path)

    with xml_path.open('rb') as f:
        biblioteca = plistlib.load(f)

    tracks = biblioteca.get('Tracks', {})

    registros = []

    for track_id, track_info in tracks.items():
        registro = track_info.copy()
        registro["Track_ID"] = track_id
        registros.append(registro)

    df = pd.DataFrame(registros)

    return df

def salvar_em_sqlite(df, caminho_csv):
    caminho_csv = Path(caminho_csv)
    caminho_db = caminho_csv.with_suffix(".db")

    conn = sqlite3.connect(caminho_db)
    df.to_sql("itunes_library", conn, if_exists="replace", index=False)
    conn.close()

    print(f"Banco SQLite criado: {caminho_db}")

def extrair_ultimo_album_por_artista(xml_path):
    xml_path = Path(xml_path)

    if not xml_path.exists():
        raise FileNotFoundError(f"Arquivo não encontrado: {xml_path}")

    with xml_path.open('rb') as f:
        biblioteca = plistlib.load(f)

    tracks = biblioteca.get('Tracks', {})
    artistas = defaultdict(dict)

    for track_info in tracks.values():
        artista = track_info.get('Artist')
        album = track_info.get('Album')
        ano = track_info.get('Year')
        tipo = track_info.get('Track Type')

        if not artista or not album:
            continue

        if ano is None:
            ano = 0

        # guarda ano e tipo juntos
        artistas[artista][album] = {
            "ano": ano,
            "tipo": tipo
        }

    resultado = {}

    for artista, albuns in artistas.items():
        album_mais_recente = max(albuns.items(), key=lambda x: x[1]["ano"])

        resultado[artista] = {
            "album": album_mais_recente[0],
            "ano": album_mais_recente[1]["ano"],
            "tipo": album_mais_recente[1]["tipo"]
        }

    return resultado


def gerar_csv(resultado, caminho_saida):
    caminho_saida = Path(caminho_saida)

    with caminho_saida.open("w", newline="", encoding="utf-8") as csvfile:
        writer = csv.writer(csvfile, delimiter = "|" , quoting=csv.QUOTE_ALL)
        writer.writerow(["Artista", "Album", "Ano", "Tipo"])

        for artista in sorted(resultado.keys()):
            album = resultado[artista]["album"]
            ano = resultado[artista]["ano"]
            tipo = resultado[artista]["tipo"]
            writer.writerow([artista, album, ano, tipo])


if __name__ == "__main__":
    xml_path = r"C:\Temp\Biblioteca.xml"
    saida_csv = r"C:\Temp\ultimos_albuns_por_artista.csv"

    # 1) Carrega biblioteca inteira
    df_biblioteca = biblioteca_para_dataframe(xml_path)

    # 2) Salva banco SQLite completo
    salvar_em_sqlite(df_biblioteca, saida_csv)

    # 3) Processa resumo por artista
    ultimos = extrair_ultimo_album_por_artista(xml_path)
    gerar_csv(ultimos, saida_csv)

    print(f"CSV gerado com sucesso: {saida_csv}")