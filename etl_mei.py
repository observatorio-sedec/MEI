from calendar import monthrange
import datetime
import os
import re
import time
import numpy as np
import pandas as pd
from pathlib import Path
import psycopg2
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import StaleElementReferenceException
import unidecode
from conexao import conexao

ROOT_PATH = Path(__file__).parent
download_dir = os.path.join(ROOT_PATH)


prefs = {
    "download.default_directory": str(download_dir),
    "download.prompt_for_download": False,
    "directory_upgrade": True,
    "safebrowsing.enabled": True
}

options = webdriver.ChromeOptions()
options.add_experimental_option("prefs", prefs)
driver = webdriver.Chrome(options=options)
municipios_mt = {
    "Acorizal": "Acorizal",
    "Agua Boa": "Água Boa",
    "Alta Floresta": "Alta Floresta",
    "Alto Araguaia": "Alto Araguaia",
    "Alto Boa Vista": "Alto Boa Vista",
    "Alto Garcas": "Alto Garças",
    "Alto Paraguai": "Alto Paraguai",
    "Alto Taquari": "Alto Taquari",
    "Apiacas": "Apiacás",
    "Araguaiana": "Araguaiana",
    "Araguainha": "Araguainha",
    "Araputanga": "Araputanga",
    "Arenapolis": "Arenápolis",
    "Aripuana": "Aripuanã",
    "Barao de Melgaco": "Barão de Melgaço",
    "Barra do Bugres": "Barra do Bugres",
    "Barra do Garcas": "Barra do Garças",
    "Boa Esperanca do Norte": "Boa Esperança do Norte",
    "Bom Jesus do Araguaia": "Bom Jesus do Araguaia",
    "Brasnorte": "Brasnorte",
    "Caceres": "Cáceres",
    "Campinapolis": "Campinápolis",
    "Campo Novo do Parecis": "Campo Novo do Parecis",
    "Campo Verde": "Campo Verde",
    "Campos de Julio": "Campos de Júlio",
    "Canabrava do Norte": "Canabrava do Norte",
    "Canarana": "Canarana",
    "Carlinda": "Carlinda",
    "Castanheira": "Castanheira",
    "Chapada dos Guimaraes": "Chapada dos Guimarães",
    "Claudia": "Cláudia",
    "Cocalinho": "Cocalinho",
    "Colider": "Colíder",
    "Colniza": "Colniza",
    "Comodoro": "Comodoro",
    "Confresa": "Confresa",
    "Conquista D Oeste": "Conquista D'Oeste",
    "Cotriguacu": "Cotriguaçu",
    "Cuiaba": "Cuiabá",
    "Curvelandia": "Curvelândia",
    "Denise": "Denise",
    "Diamantino": "Diamantino",
    "Dom Aquino": "Dom Aquino",
    "Feliz Natal": "Feliz Natal",
    "Figueiropolis D Oeste": "Figueirópolis D'Oeste",
    "Gaúcha do Norte": "Gaúcha do Norte",
    "General Carneiro": "General Carneiro",
    "Gloria D Oeste": "Glória D'Oeste",
    "Guaranta do Norte": "Guarantã do Norte",
    "Guiratinga": "Guiratinga",
    "Indiavai": "Indiavaí",
    "Ipiranga do Norte": "Ipiranga do Norte",
    "Itanhanga": "Itanhangá",
    "Itauba": "Itaúba",
    "Itiquira": "Itiquira",
    "Jaciara": "Jaciara",
    "Jangada": "Jangada",
    "Jauru": "Jauru",
    "Juara": "Juara",
    "Juina": "Juína",
    "Juruena": "Juruena",
    "Juscimeira": "Juscimeira",
    "Lambari D Oeste": "Lambari D'Oeste",
    "Lucas do Rio Verde": "Lucas do Rio Verde",
    "Luciara": "Luciara",
    "Marcelandia": "Marcelândia",
    "Matupa": "Matupá",
    "Mirassol D Oeste": "Mirassol D'Oeste",
    "Nobres": "Nobres",
    "Nortelandia": "Nortelândia",
    "Nossa Senhora do Livramento": "Nossa Senhora do Livramento",
    "Nova Bandeirantes": "Nova Bandeirantes",
    "Nova Brasilandia": "Nova Brasilândia",
    "Nova Canaã do Norte": "Nova Canaã do Norte",
    "Nova Guarita": "Nova Guarita",
    "Nova Lacerda": "Nova Lacerda",
    "Nova Marilandia": "Nova Marilândia",
    "Nova Maringa": "Nova Maringá",
    "Nova Monte Verde": "Nova Monte Verde",
    "Nova Mutum": "Nova Mutum",
    "Nova Olimpia": "Nova Olímpia",
    "Nova Santa Helena": "Nova Santa Helena",
    "Nova Ubirata": "Nova Ubiratã",
    "Nova Xavantina": "Nova Xavantina",
    "Novo Horizonte do Norte": "Novo Horizonte do Norte",
    "Novo Mundo": "Novo Mundo",
    "Novo Santo Antonio": "Novo Santo Antônio",
    "Novo Sao Joaquim": "Novo São Joaquim",
    "Nova Nazare": "Nova Nazaré",
    "Paranaita": "Paranaíta",
    "Paranatinga": "Paranatinga",
    "Pedra Preta": "Pedra Preta",
    "Peixoto de Azevedo": "Peixoto de Azevedo",
    "Planalto da Serra": "Planalto da Serra",
    "Poconé": "Poconé",
    "Pontal do Araguaia": "Pontal do Araguaia",
    "Ponte Branca": "Ponte Branca",
    "Pontes e Lacerda": "Pontes e Lacerda",
    "Porto Alegre do Norte": "Porto Alegre do Norte",
    "Porto dos Gauchos": "Porto dos Gaúchos",
    "Porto Esperidiao": "Porto Esperidião",
    "Porto Estrela": "Porto Estrela",
    "Poxoreo": "Poxoréu",
    "Primavera do Leste": "Primavera do Leste",
    "Querencia": "Querência",
    "Reserva do Cabacal": "Reserva do Cabaçal",
    "Ribeirao Cascalheira": "Ribeirão Cascalheira",
    "Ribeiraozinho": "Ribeirãozinho",
    "Rio Branco": "Rio Branco",
    "Rondonopolis": "Rondonópolis",
    "Rondolandia": "Rondolândia",
    "Rosario Oeste": "Rosário Oeste",
    "Salto do Ceu": "Salto do Céu",
    "Santa Carmen": "Santa Carmem",
    "Santa Cruz do Xingu": "Santa Cruz do Xingu",
    "Santa Rita do Trivelato": "Santa Rita do Trivelato",
    "Santa Terezinha": "Santa Terezinha",
    "Santo Afonso": "Santo Afonso",
    "Santo Antonio do Leste": "Santo Antônio do Leste",
    "Santo Antonio Do Leverger": "Santo Antônio de Leverger",
    "Sao Felix do Araguaia": "São Félix do Araguaia",
    "Sao Jose do Povo": "São José do Povo",
    "Sao Jose do Rio Claro": "São José do Rio Claro",
    "Sao Jose do Xingu": "São José do Xingu",
    "Sao Pedro da Cipa": "São Pedro da Cipa",
    "Sao Jose Dos Quatro Marcos": "São José dos Quatro Marcos",
    "Sapezal": "Sapezal",
    "Serra Nova Dourada": "Serra Nova Dourada",
    "Sinop": "Sinop",
    "Sorriso": "Sorriso",
    "Tabapora": "Tabaporã",
    "Tangara da Serra": "Tangará da Serra",
    "Tapurah": "Tapurah",
    "Terra Nova do Norte": "Terra Nova do Norte",
    "Tesouro": "Tesouro",
    "Torixoreu": "Torixoréu",
    "Uniao do Sul": "União do Sul",
    "Vale de Sao Domingos": "Vale de São Domingos",
    "Varzea Grande": "Várzea Grande",
    "Vera": "Vera",
    "Vila Bela da Santissima Trindade": "Vila Bela da Santíssima Trindade",
    "Vila Rica": "Vila Rica"
}

def executar_sql(df_sexo, df_forma, df_faixa_etaria, df_serie_historica):
    try:
        with conexao.cursor() as cur:
            # Define o schema a ser usado
            cur.execute('SET search_path TO mei, public')

            # Criação das tabelas, se não existirem
            cur.execute('''
                CREATE TABLE IF NOT EXISTS mei.mei_sexo (
                    codigo_cnae TEXT,
                    descricao_cnae TEXT,
                    total NUMERIC,
                    total_masc NUMERIC,
                    total_fem NUMERIC,
                    municipio TEXT
                );
            ''')

            cur.execute('''
                CREATE TABLE IF NOT EXISTS mei.mei_forma_atuacao (
                    forma_atuacao TEXT,
                    quantidade_mei NUMERIC,
                    municipio TEXT
                );
            ''')

            cur.execute('''
                CREATE TABLE IF NOT EXISTS mei.mei_faixa_etaria (
                    faixa_etaria TEXT,
                    quantidade_mei NUMERIC,
                    municipio TEXT
                );
            ''')
            cur.execute('''
                CREATE TABLE IF NOT EXISTS mei.mei_serie_historica (
                    municipio TEXT,
                    quantidade_mei NUMERIC,
                    data_referencia DATE
                );
            ''')

            # Função auxiliar para truncar tabela se ela existir
            def truncar_tabela(nome_tabela):
                cur.execute(f'''
                    SELECT 1
                    FROM information_schema.tables
                    WHERE table_schema = 'mei' AND table_type = 'BASE TABLE' AND table_name = %s;
                ''', (nome_tabela,))
                resultado = cur.fetchone()
                if resultado and resultado[0] == 1:
                    cur.execute(f'TRUNCATE TABLE mei.{nome_tabela};')

            # Truncando as tabelas
            truncar_tabela('mei_sexo')
            truncar_tabela('mei_forma_atuacao')
            truncar_tabela('mei_faixa_etaria')
            truncar_tabela('mei_serie_historica')

            # Inserindo dados em mei_sexo
            dados_mei_sexo = [
                (
                    row['CODIGO_CNAE'],
                    row['DESCRICAO_CNAE'],
                    row['TOTAL'],
                    row['TOTAL_MASCULINO'],
                    row['TOTAL_FEMININO'],
                    row['Municipio']
                )
                for _, row in df_sexo.iterrows()
            ]

            cur.executemany('''
                INSERT INTO mei.mei_sexo (codigo_cnae, descricao_cnae, total, total_masc, total_fem, municipio)
                VALUES (%s, %s, %s, %s, %s, %s)
            ''', dados_mei_sexo)

            # Inserindo dados em mei_forma_atuacao
            dados_mei_forma = [
                (
                    row['FORMA_ATUACAO'],
                    row['Quantidade_MEI'],
                    row['Municipio']
                )
                for _, row in df_forma.iterrows()
            ]

            cur.executemany('''
                INSERT INTO mei.mei_forma_atuacao (forma_atuacao, quantidade_mei, municipio)
                VALUES (%s, %s, %s)
            ''', dados_mei_forma)

            # Inserindo dados em mei_faixa_etaria
            dados_mei_faixa = [
                (
                    row['FAIXA_ETARIA'],
                    row['Quantidade_MEI'],
                    row['Municipio']
                )
                for _, row in df_faixa_etaria.iterrows()
            ]

            cur.executemany('''
                INSERT INTO mei.mei_faixa_etaria (faixa_etaria, quantidade_mei, municipio)
                VALUES (%s, %s, %s)
            ''', dados_mei_faixa)
            
            
            # Inserindo dados em mei_serie_historica
            dados_mei_serie_historica = [
                (
                    row['MUNICIPIO'],
                    row['TOTAL'],
                    row['Data_referencia']
                )
                for _, row in df_serie_historica.iterrows()
            ]

            cur.executemany('''
                INSERT INTO mei.mei_serie_historica (municipio, quantidade_mei, data_referencia)
                VALUES (%s, %s, %s)
            ''', dados_mei_serie_historica)

        # Commit após todas as operações com sucesso
        conexao.commit()
        print("Dados inseridos com sucesso.")

    except Exception as e:
        conexao.rollback()
        print(f"Erro ao executar SQL: {e}")
    
    
def formatar_municipio(nome):
    nome = re.sub(r'\s+', ' ', nome.strip())  
    chave_normalizada = unidecode.unidecode(nome).upper()
    
    for k, v in municipios_mt.items():
        if unidecode.unidecode(k).upper() == chave_normalizada:
            return v
    
    return nome.title()

def pagina_central():
    url_central = 'http://www22.receita.fazenda.gov.br/inscricaomei/private/pages/relatorios/opcoesRelatorio.jsf'
    driver.get(url_central)

# Função auxiliar para aguardar elemento não estar mais "stale"
def wait_until_not_stale(element, timeout=10):
    end_time = time.time() + timeout
    while time.time() < end_time:
        try:
            _ = element.is_enabled()
            return element
        except StaleElementReferenceException:
            time.sleep(0.5)
    raise TimeoutError("Elemento ficou stale por tempo demais.")

def scraping_sexo():
    # CLIQUE NO MENU "CNAE UF/Município/Sexo"
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, '/html/body/table/tbody/tr[2]/td/form/div/div/div[1]/ul/li[7]/a'))
    ).click()
    # SELECIONA A UF (ex: opção 14)
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, '/html/body/div/form/div/div/div[1]/div/div/div/div[1]/div[2]/div[1]/div[2]/select'))
    ).click()
    driver.find_element(By.XPATH, '/html/body/div/form/div/div/div[1]/div/div/div/div[1]/div[2]/div[1]/div[2]/select/option[14]').click()

    df = pd.DataFrame()

    for muni in range(2, 143):
        print(f"Município {muni}...")

        try:
            select_xpath = '/html/body/div/form/div/div/div/div/div/div/div[1]/div[2]/div[2]/div[2]/select'
            option_xpath = f'{select_xpath}/option[{muni}]'

            # ABRE O SELECT
            municipio_select = WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.XPATH, select_xpath))
            )
            municipio_select.click()

            # SELEÇÃO DO MUNICIPIO
            municipio_option = WebDriverWait(driver, 10).until(
                EC.element_to_be_clickable((By.XPATH, option_xpath))
            )
            municipio_option = wait_until_not_stale(municipio_option)
            municipio_option.click()
            municipio_option = municipio_option.text

            # BOTÃO CONSULTAR
            consultar_btn_xpath = '/html/body/div/form/div/div/div[1]/div/div/div/div[1]/div[2]/div[3]/input[1]'
            WebDriverWait(driver, 10).until(
                EC.element_to_be_clickable((By.XPATH, consultar_btn_xpath))
            ).click()
            
            time.sleep(3)
            # AGUARDA O BOTAO DE DOWNLOAD FICAR DISPONÍVEL
            btn_download_xpath = '/html/body/div/form/div/div/div[1]/div/div/div/div[1]/div[2]/div[3]/input[3]'
            WebDriverWait(driver, 15).until(
                EC.element_to_be_clickable((By.XPATH, btn_download_xpath))
            ).click()

            # AGUARDA O BOTAO DE DOWNLOAD FICAR DISPONÍVEL
            file_path = os.path.join(download_dir, 'relatorio_mei.csv')
            timeout = 30
            for _ in range(timeout):
                if os.path.exists(file_path):
                    break
                time.sleep(1)
            else:
                print(f"[!] Timeout no download - município {muni}")
                continue
            time.sleep(3)  
            # Verifica se o arquivo é válido    
            with open(file_path, 'r', encoding='latin1') as f:
                content = f.read() 
            if "html" in content.lower() or "erro" in content.lower() or content.count(',') < 2:
                print(f"[!] Arquivo inválido no município {muni}. Pulando...")
                os.remove(file_path)
                continue

            df_novo = pd.read_csv(file_path, sep=',', encoding='latin1', on_bad_lines='skip')
            df_novo['Municipio'] = municipio_option
            df_novo['Municipio'] = df_novo['Municipio'].apply(formatar_municipio)
            df = pd.concat([df, df_novo], ignore_index=True)

            os.remove(file_path)

        except Exception as e:
            print(f"[!] Erro no município {muni}: {e}")
            continue
    return df

def scraping_forma():
    # Clica no menu "Forma de Atuação/Brasil/UF/Município"
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, '/html/body/table/tbody/tr[2]/td/form/div/div/div[1]/ul/li[8]/a'))
    ).click()

    # SELECIONA A UF (ex: opção 14)
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, '/html/body/div/form/div/div/div[1]/div/div/div/div[1]/div[2]/div[1]/div/div[2]/select'))
    ).click()
    
    driver.find_element(By.XPATH, '/html/body/div/form/div/div/div/div/div/div/div[1]/div[2]/div[1]/div/div[2]/select/option[14]').click()
    df = pd.DataFrame()

    for muni in range(2, 143):

        try:
            select_xpath = '/html/body/div/form/div/div/div/div/div/div/div[1]/div[2]/div[2]/div/div[2]/select'
            option_xpath = f'{select_xpath}/option[{muni}]'

            # ABRE O SELECT
            municipio_select = WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.XPATH, select_xpath))
            )
            municipio_select.click()

            # SELEÇÃO DO MUNICIPIO
            municipio_option = WebDriverWait(driver, 10).until(
                EC.element_to_be_clickable((By.XPATH, option_xpath))
            )
            municipio_option = wait_until_not_stale(municipio_option)
            municipio_option.click()
            municipio_option = municipio_option.text
            print(f"Selecionado: {municipio_option}")

            # BOTÃO CONSULTAR
            consultar_btn_xpath = '/html/body/div/form/div/div/div/div/div/div/div[1]/div[2]/div[3]/input[1]'
            WebDriverWait(driver, 10).until(
                EC.element_to_be_clickable((By.XPATH, consultar_btn_xpath))
            ).click()
            
            time.sleep(3)
            # AGUARDA O BOTAO DE DOWNLOAD FICAR DISPONÍVEL
            btn_download_xpath = '/html/body/div/form/div/div/div[1]/div/div/div/div[1]/div[2]/div[3]/input[3]'
            WebDriverWait(driver, 15).until(
                EC.element_to_be_clickable((By.XPATH, btn_download_xpath))
            ).click()

            # AGUARDA O BOTAO DE DOWNLOAD FICAR DISPONÍVEL
            file_path = os.path.join(download_dir, 'relatorio_mei.csv')
            timeout = 30
            for _ in range(timeout):
                if os.path.exists(file_path):
                    break
                time.sleep(1)
            else:
                print(f"[!] Timeout no download - município {muni}")
                continue
            time.sleep(2)  
            # Verifica se o arquivo é válido    
            with open(file_path, 'r', encoding='latin1') as f:
                content = f.read()

            if "html" in content.lower() or "erro" in content.lower() or content.count(',') < 2:
                print(f"[!] Arquivo inválido no município {muni}. Pulando...")
                os.remove(file_path)
                continue

            df_novo = pd.read_csv(file_path, sep=',', encoding='latin1', on_bad_lines='skip')
            df_novo['Municipio'] = municipio_option
            df_novo['Municipio'] = df_novo['Municipio'].apply(formatar_municipio)
            df_novo['FORMA_ATUACAO'] = df_novo['FORMA_ATUACAO'].replace(r'^\s*$', np.nan, regex=True)
            df_novo = df_novo.dropna(subset=['FORMA_ATUACAO'])
            df_novo = df_novo.drop(columns=['%_EM_RELACAO_A_UF','%_EM_RELACAO_A_MUNICIPIO'])
            df_novo = df_novo.rename(columns={'No._MEI':'Quantidade_MEI'})
            df = pd.concat([df, df_novo], ignore_index=True)

            os.remove(file_path)

        except Exception as e:
            print(f"[!] Erro no município {muni}: {e}")
            continue
    return df

def scraping_faixa():
    # Clica no menu "CNAE UF/Município/Sexo"
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, '/html/body/table/tbody/tr[2]/td/form/div/div/div[1]/ul/li[9]/a'))
    ).click()

    # SELECIONA A UF (ex: opção 14)
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, '/html/body/div/form/div/div/div/div/div/div/div[1]/div[2]/div[1]/div/div[2]/select'))
    ).click()
    
    driver.find_element(By.XPATH, '/html/body/div/form/div/div/div/div/div/div/div[1]/div[2]/div[1]/div/div[2]/select/option[14]').click()
    df = pd.DataFrame()


    # Loop pelos municípios
    for muni in range(2, 143):

        try:
            select_xpath = '/html/body/div/form/div/div/div/div/div/div/div[1]/div[2]/div[2]/div/div[2]/select'
            option_xpath = f'{select_xpath}/option[{muni}]'

            # ABRE O SELECT
            municipio_select = WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.XPATH, select_xpath))
            )
            municipio_select.click()

            # SELEÇÃO DO MUNICIPIO
            municipio_option = WebDriverWait(driver, 10).until(
                EC.element_to_be_clickable((By.XPATH, option_xpath))
            )
            municipio_option = wait_until_not_stale(municipio_option)
            municipio_option.click()
            municipio_option = municipio_option.text
            # print(f"Selecionado: {municipio_option}")

            # BOTÃO CONSULTAR
            consultar_btn_xpath = '/html/body/div/form/div/div/div/div/div/div/div[1]/div[2]/div[3]/input[1]'
            WebDriverWait(driver, 10).until(
                EC.element_to_be_clickable((By.XPATH, consultar_btn_xpath))
            ).click()
            
            time.sleep(3)
            # AGUARDA O BOTAO DE DOWNLOAD FICAR DISPONÍVEL
            btn_download_xpath = '/html/body/div/form/div/div/div[1]/div/div/div/div[1]/div[2]/div[3]/input[3]'
            WebDriverWait(driver, 15).until(
                EC.element_to_be_clickable((By.XPATH, btn_download_xpath))
            ).click()

            # AGUARDA O BOTAO DE DOWNLOAD FICAR DISPONÍVEL
            file_path = os.path.join(download_dir, 'relatorio_mei.csv')
            timeout = 30
            for _ in range(timeout):
                if os.path.exists(file_path):
                    break
                time.sleep(1)
            else:
                print(f"[!] Timeout no download - município {muni}")
                continue
            time.sleep(2)  
            # Verifica se o arquivo é válido    
            with open(file_path, 'r', encoding='latin1') as f:
                content = f.read()

            if "html" in content.lower() or "erro" in content.lower() or content.count(',') < 2:
                print(f"[!] Arquivo inválido no município {muni}. Pulando...")
                os.remove(file_path)
                continue

            df_novo = pd.read_csv(file_path, sep=',', encoding='latin1', on_bad_lines='skip')
            df_novo['Municipio'] = municipio_option
            df_novo['Municipio'] = df_novo['Municipio'].apply(formatar_municipio)
            df_novo.rename(columns={'No. MEI': 'Quantidade_MEI'}, inplace=True)
            df = pd.concat([df, df_novo], ignore_index=True)
            os.remove(file_path)

        except Exception as e:
            print(f"[!] Erro no município {muni}: {e}")
            continue
    return df

ano_atual = datetime.datetime.now().year
mes_atual = datetime.datetime.now().month
def mei_serie_historica():
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, '/html/body/table/tbody/tr[2]/td/form/div/div/div[1]/ul/li[2]/a'))
    ).click()

    # SELECIONA A UF (ex: opção 14)
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, '/html/body/div/form/div/div/div[1]/div/div/div/div[1]/div[2]/div[1]/div/div[2]/select'))
    ).click()
    driver.find_element(By.XPATH, '/html/body/div/form/div/div/div/div/div/div/div[1]/div[2]/div[1]/div/div[2]/select/option[14]').click()
    df = pd.DataFrame()
    
    #CLICA EM TODOS OS MUNICIPIOS
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, '/html/body/div/form/div/div/div[1]/div/div/div/div[1]/div[2]/div[1]/div[2]/div[2]/input'))
    ).click()
    
    #CLICA NO ICONE DO CALENDARIO
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, '/html/body/div/form/div/div/div[1]/div/div/div/div[1]/div[2]/div[1]/div[1]/div[2]/span/img'))
    ).click()
    
    #CLICA NA LABEL MES, ANO
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, '/html/body/div/form/div/div/div[1]/div/div/div/div[1]/div[2]/div[1]/div[1]/div[2]/table[1]/tbody/tr[1]/td/table/tbody/tr/td[3]'))
    ).click()
    #SELECIONA MES DE JANEIRO
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, '/html/body/div/form/div/div/div[1]/div/div/div/div[1]/div[2]/div[1]/div[1]/div[2]/table[2]/tbody/tr/td/div/table/tbody/tr[1]/td[1]/div'))
    ).click()
    
    #SELECIONA O MES DE 2021
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, '/html/body/div/form/div/div/div[1]/div/div/div/div[1]/div[2]/div[1]/div[1]/div[2]/table[2]/tbody/tr/td/div/table/tbody/tr[2]/td[3]/div'))
    ).click()
    
    #CLICA NO OK
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, '/html/body/div/form/div/div/div[1]/div/div/div/div[1]/div[2]/div[1]/div[1]/div[2]/table[2]/tbody/tr/td/div/table/tbody/tr[7]/td[1]/div'))
    ).click()
    for ano in range(2021, ano_atual + 1): 
        for mes in range(1, 13):   
            ultimo_dia = monthrange(ano, mes)[1]
            WebDriverWait(driver, 10).until(
                EC.presence_of_all_elements_located((By.CSS_SELECTOR, "td.rich-calendar-cell"))
            )

            # Encontra o <td> que contém exatamente o último dia
            todos_dias = driver.find_elements(By.CSS_SELECTOR, "td.rich-calendar-cell")

            for dia in todos_dias:
                try:
                    if not dia.is_displayed() or not dia.is_enabled():
                        continue

                    classes = dia.get_attribute("class")
                    if "rich-calendar-boundary-dates" in classes:
                        continue  # pula dias do mês anterior ou próximo

                    texto = dia.text.strip()
                    if texto == str(ultimo_dia):
                        dia.click()
                        # BOTÃO CONSULTAR
                        consultar_btn_xpath = '/html/body/div/form/div/div/div/div/div/div/div[1]/div[2]/div[3]/input[1]'
                        WebDriverWait(driver, 10).until(
                            EC.element_to_be_clickable((By.XPATH, consultar_btn_xpath))
                        ).click()
                        
                        time.sleep(3)
                        # AGUARDA O BOTAO DE DOWNLOAD FICAR DISPONÍVEL
                        btn_download_xpath = '/html/body/div/form/div/div/div[1]/div/div/div/div[1]/div[2]/div[3]/input[3]'
                        WebDriverWait(driver, 15).until(
                            EC.element_to_be_clickable((By.XPATH, btn_download_xpath))
                        ).click()

                        # AGUARDA O BOTAO DE DOWNLOAD FICAR DISPONÍVEL
                        file_path = os.path.join(download_dir, 'relatorio_mei.csv')
                        timeout = 30
                        for _ in range(timeout):
                            if os.path.exists(file_path):
                                break
                            time.sleep(1)
                        else:
                            print(f"[!] Timeout no download - município")
                            continue
                        time.sleep(2)  
                        # Verifica se o arquivo é válido    
                        with open(file_path, 'r', encoding='latin1') as f:
                            content = f.read()

                        if "html" in content.lower() or "erro" in content.lower() or content.count(',') < 2:
                            print(f"[!] Arquivo inválido no município. Pulando...")
                            os.remove(file_path)
                            continue
                        #CLICA NO ICONE DO CALENDARIO
                        WebDriverWait(driver, 10).until(
                            EC.element_to_be_clickable((By.XPATH, '/html/body/div/form/div/div/div[1]/div/div/div/div[1]/div[2]/div[1]/div[1]/div[2]/span/img'))
                        ).click()
                        #CLICA NO ICONE DE AVANÇAR MÊS
                        WebDriverWait(driver, 10).until(
                            EC.element_to_be_clickable((By.XPATH, '/html/body/div/form/div/div/div[1]/div/div/div/div[1]/div[2]/div[1]/div[1]/div[2]/table/tbody/tr[1]/td/table/tbody/tr/td[4]/div'))
                        ).click()
                        df_novo = pd.read_csv(file_path, sep=',', encoding='latin1', on_bad_lines='skip')
                        df_novo['MUNICIPIO'] = df_novo['MUNICIPIO'].apply(formatar_municipio)
                        df_novo['Data_referencia'] = pd.to_datetime(f'{ano}-{mes:02d}-{ultimo_dia:02d}')
                        df = pd.concat([df, df_novo], ignore_index=True)
                        os.remove(file_path)
                        if mes == mes_atual:
                            break
                except Exception as e:
                    print(f"Erro ao verificar dia: {e}")
               

    return df
pagina_central()
df_sexo = scraping_sexo()
print(df_sexo)

pagina_central()
df_forma = scraping_forma()
print(df_forma)

pagina_central()
df_faixa_etaria = scraping_faixa()
print(df_faixa_etaria.columns.tolist())

pagina_central()
df_serie_historica = mei_serie_historica()
print(df_serie_historica)

driver.quit()

df_sexo.to_excel("mei_sexo.xlsx", index=False)
df_forma.to_excel("mei_forma.xlsx", index=False)
df_faixa_etaria.to_excel("mei_faixa_etaria.xlsx", index=False)
df_serie_historica.to_excel("mei_serie_historica.xlsx", index=False)

if __name__ == "__main__":
    executar_sql(df_sexo, df_forma, df_faixa_etaria, df_serie_historica)
