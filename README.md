# 🎵 iTunes XML Library Analyzer

## Extração de Último Álbum por Artista + Persistência SQLite

Projeto em Python para:

-   Ler uma biblioteca exportada do iTunes / Apple Music em formato XML
    (plist)
-   Persistir integralmente todos os dados da biblioteca em SQLite
-   Identificar o álbum mais recente por artista
-   Gerar CSV customizável contendo:
    -   Artista
    -   Álbum
    -   Ano
    -   Tipo (Track Type)

------------------------------------------------------------------------

## 📌 Funcionalidades

-   Leitura de XML exportado do iTunes\
-   Conversão completa da biblioteca para DataFrame (Pandas)\
-   Persistência integral em banco SQLite\
-   Remoção de duplicidade de álbuns por artista\
-   Identificação do álbum mais recente (por ano)\
-   Inclusão do campo Track Type no CSV final\
-   Separador CSV customizável\
-   Compatível com Windows, Linux e macOS

------------------------------------------------------------------------

## 🏗 Arquitetura do Fluxo

XML (iTunes) ↓ DataFrame (Pandas) ↓ SQLite (.db) ↓ Processamento por
Artista ↓ CSV Final

------------------------------------------------------------------------

## 📂 Arquivos Gerados

Se o CSV for definido como:

ultimos_albuns_por_artista.csv

O projeto automaticamente criará:

-   ultimos_albuns_por_artista.csv\
-   ultimos_albuns_por_artista.db

Tabela SQLite criada:

itunes_library

------------------------------------------------------------------------

## 📄 Estrutura do CSV Final

Exemplo:

"Artista"\|"Album"\|"Ano"\|"Tipo" "Iron Maiden"\|"The Final
Frontier"\|"2010"\|"File"

Colunas:

-   Artista → Artist\
-   Album → Album\
-   Ano → Year\
-   Tipo → Track Type

------------------------------------------------------------------------

## ⚙ Requisitos

-   Python 3.8+
-   pandas

Instalação:

pip install pandas

------------------------------------------------------------------------

## 🚀 Como Utilizar

1.  Exporte sua biblioteca do iTunes (XML)
2.  Ajuste o bloco principal do script
3.  Execute:

python itunes_xmls_parser.py

------------------------------------------------------------------------

## 🧠 Consultas SQL Possíveis

Exemplo:

SELECT Artist, COUNT(*) FROM itunes_library GROUP BY Artist ORDER BY
COUNT(*) DESC;

------------------------------------------------------------------------

## 📜 Licença

MIT License

Permission is hereby granted, free of charge, to any person obtaining a
copy of this software and associated documentation files (the
"Software"), to deal in the Software without restriction, including
without limitation the rights to use, copy, modify, merge, publish,
distribute, sublicense, and/or sell copies of the Software.
