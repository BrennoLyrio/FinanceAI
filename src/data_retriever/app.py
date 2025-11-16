import sqlite3 
import os
from dotenv import load_dotenv

load_dotenv()

def create_conn():
        
    DATABASE_URL = os.getenv("DATABASE_URL")
    caminho_banco = DATABASE_URL.split("sqlite:///")[1]

    # Torna o caminho absoluto em relação à raiz do projeto (onde está o .env)
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # sobe dois níveis até a raiz
    caminho_absoluto_banco = os.path.join(BASE_DIR, caminho_banco)

    # Conectar ao banco de dados SQLite
    conn = sqlite3.connect(caminho_absoluto_banco)
    return conn


def select_from_sector(sector_name):
    conn = create_conn()
    cursor = conn.cursor()

    # Use parameterized query to properly handle string values
    cursor.execute('SELECT * FROM empresas WHERE Sector = ?', (sector_name,))
    dataset = cursor.fetchall()

    symbols = []

    for data in dataset:
        # Access the first element (index 0) of each tuple
        symbols.append(data[0])
    
    conn.close()
    return symbols

def get_liquidez_corrente_params_from_symbol(symbol):
    conn = create_conn()
    cursor = conn.cursor()

    try:
        cursor.execute('SELECT * FROM empresas_balanco WHERE Symbol = ?', (symbol,))
        dataset = cursor.fetchall()
        conn.close()
        return dataset
    except:
        return None
