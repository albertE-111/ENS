import requests
import os
import datetime


def download_ens_html(token_id="439582985"):
    # 1. URL definieren
    url = f"https://app.ens.domains/{token_id}.eth/register"

    # 2. Unterordner "reqwests" erstellen, falls nicht vorhanden
    folder_name = "reqwests"
    if not os.path.exists(folder_name):
        os.makedirs(folder_name)

    # 3. Zeitstempel und Dateiname generieren
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    file_name = f"{token_id}+{timestamp}.html"
    file_path = os.path.join(folder_name, file_name)

    try:
        # 4. HTTP Request ausführen (mit Header, um nicht blockiert zu werden)
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        response = requests.get(url, headers=headers)
        response.raise_for_status()  # Prüft auf Fehler (z.B. 404 oder 500)

        # 5. HTML in die Datei schreiben
        with open(file_path, "w", encoding="utf-8") as file:
            file.write(response.text)

        print(f"Erfolgreich gespeichert: {file_path}")

    except requests.exceptions.RequestException as e:
        print(f"Fehler beim Request: {e}")


from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager


def check_ens_expiration_1(ens_name="439582985.eth"):
    url = f"https://app.ens.domains/{ens_name}.eth/register"
    # --- HEADLESS SETUP ---


    # Chrome Optionen (Headless, wenn du kein Fenster sehen willst)
    chrome_options = Options()
    chrome_options.add_argument("--headless=new")  # Aktiviert den Modus ohne Fenster
    chrome_options.add_argument("--disable-gpu")  # Empfohlen für Windows-Systeme
    chrome_options.add_argument("--window-size=1920,1080")  # Verhindert Layout-Fehler im Hintergrund
    # chrome_options.add_argument("--headless") # Auskommentieren, wenn du den Browser sehen willst

    # Treiber Setup
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=chrome_options)

    try:
        driver.get(url)

        # Warte bis zu 15 Sekunden, bis der Text "has expired" im Body auftaucht
        search_text = f"{ens_name}.eth has expired"

        # Wir warten, bis der spezifische Text irgendwo auf der Seite erscheint
        wait = WebDriverWait(driver, 100)
        a = """<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" fill="none">"""
        expired_element_found = wait.until(
            EC.presence_of_element_located((By.XPATH, f"//*[contains(text(), '{a}')]"))
        )

        if expired_element_found:
            print(f"GEFUNDEN: Die Domain {ens_name}.eth ist abgelaufen.")
            return True

    except Exception as e:
        print(f"NICHT GEFUNDEN oder Fehler: Der Text '{ens_name}.eth has expired' wurde nicht rechtzeitig geladen.")
        return False

    finally:
        driver.quit()


from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import time


def check_ens_expiration_fixed(token_id="439582985"):
    ens_name = f"{token_id}.eth"
    url = f"https://app.ens.domains/{ens_name}/register"

    chrome_options = Options()
    chrome_options.add_argument("--headless=new")  # Aktiviert den Modus ohne Fenster
    chrome_options.add_argument("--disable-gpu")  # Empfohlen für Windows-Systeme
    chrome_options.add_argument("--window-size=1920,1080")  # Verhindert Layout-Fehler im Hintergrund
    # chrome_options.add_argument("--headless") # Auskommentieren, wenn du den Browser sehen willst
    chrome_options.add_argument("--headless=new")
    # WICHTIG: Ein echter User-Agent, um Bot-Blockaden zu umgehen
    chrome_options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")
    chrome_options.add_argument("--disable-blink-features=AutomationControlled")

    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=chrome_options)
    result_list=[]
    try:
        driver.get(url)

        # Wir warten kurz, bis die Seite grundsätzlich geladen ist
        time.sleep(5)

        # Wir prüfen den gesamten Text der Seite (das umgeht XPATH-Probleme)
        page_text = driver.find_element(By.TAG_NAME, "body").text

        if "has expired" in page_text and token_id in page_text:
            print(f"ERFOLG: {ens_name} ist abgelaufen.")
            return True
        else:
            # Debug: Speichere einen Screenshot, um zu sehen, was der Bot sieht
            folder_name = "debug_screen"
            if not os.path.exists(folder_name):
                os.makedirs(folder_name)

            # 3. Zeitstempel und Dateiname generieren
            timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
            file_name = f"{token_id}+{timestamp}.png"
            file_path = os.path.join(folder_name, file_name)
            #driver.save_screenshot(file_name)
            #print("STATUS: Text nicht gefunden. Screenshot 'debug_screen.png' wurde erstellt.")

            if driver.find_element(By.TAG_NAME, "body").text:
                page_text = driver.find_element(By.TAG_NAME, "body").text
                search_pattern = f"Register {token_id}.eth"
                if search_pattern.lower() in page_text.lower():
                    #print(f"GEFUNDEN: Der Text '{search_pattern}' verfügbar. ################################################################")
                    # Hier kannst du deine Logik fortsetzen
                    return True
                else:
                    #print(f"NICHT GEFUNDEN: '{search_pattern}' nicht verfügbar.")
                    return False



    except Exception as e:
        print(f"Fehler: {e}")
        return False
    finally:
        driver.quit()

def check_ens_list_expiration(list_name= "tmp",ens_list=[]):
    count = 0
    result_list = []
    for i in short_and_emoji_list:
        count = count+1
        if count%10==0:
            print("####  ",count,"  ####")
        is_expired = check_ens_expiration_fixed(i)
        if is_expired:
            result_list.append(i)
    print(result_list)
    return result_list



# Testlauf
# for i in range(99):
#     is_expired = check_ens_expiration_fixed(i)

common_english_words = [
    "the", "be", "to", "of", "and", "a", "in", "that", "have", "i",
    "it", "for", "not", "on", "with", "he", "as", "you", "do", "at",
    "this", "but", "his", "by", "from", "they", "we", "say", "her", "she",
    "or", "an", "will", "my", "one", "all", "would", "there", "their", "what",
    "so", "up", "out", "if", "about", "who", "get", "which", "go", "me",
    "when", "make", "can", "like", "time", "no", "just", "him", "know", "take",
    "person", "into", "year", "your", "good", "some", "could", "them", "see", "other",
    "than", "then", "now", "look", "only", "come", "its", "over", "think", "also",
    "back", "after", "use", "two", "how", "our", "work", "first", "well", "way",
    "even", "new", "want", "because", "any", "these", "give", "day", "most", "us"
]
crypto_web3_list = [
    "bitcoin", "ethereum", "solana", "cardano", "polkadot", "polygon", "tether", "ripple", "binance", "stable",
    "wallet", "ledger", "trezor", "metamask", "staking", "mining", "minting", "burning", "halving", "sharding",
    "defi", "dapps", "nodes", "bridge", "oracle", "liquidity", "yield", "farming", "swap", "trade",
    "token", "nft", "dao", "gas", "gwei", "hash", "block", "chain", "vault", "proxy",
    "smart", "contract", "privacy", "secure", "alpha", "beta", "mainnet", "testnet", "layer1", "layer2"
]
tech_future_list = [
    "ai", "robot", "cyber", "cloud", "data", "code", "dev", "tech", "logic", "byte",
    "pixel", "vector", "matrix", "nexus", "core", "link", "net", "web", "host", "base",
    "quantum", "neural", "bionic", "sync", "flow", "stream", "click", "scan", "print", "space",
    "future", "vision", "smart", "nano", "macro", "digital", "virtual", "hybrid", "remote", "online",
    "automaton", "script", "engine", "system", "portal", "signal", "radar", "sonar", "laser", "pulse"
]
status_gaming_list = [
    "king", "queen", "boss", "lord", "hero", "star", "pro", "elite", "vip", "rich",
    "gold", "silver", "diamond", "ruby", "lux", "royal", "prime", "top", "max", "best",
    "club", "group", "team", "clan", "guild", "player", "gamer", "play", "win", "skill",
    "epic", "rare", "legend", "mythic", "god", "titan", "ace", "power", "glory", "champion",
    "alpha", "omega", "master", "grand", "super", "ultra", "mega", "hyper", "sonic", "apex"
]
lifestyle_business_list = [
    "home", "work", "shop", "pay", "bank", "cash", "fund", "invest", "trust", "safe",
    "life", "love", "health", "fit", "food", "chef", "art", "music", "film", "news",
    "media", "social", "chat", "mail", "blog", "trip", "travel", "fly", "drive", "car",
    "green", "blue", "red", "black", "white", "earth", "world", "global", "local", "urban",
    "trend", "style", "mode", "vibe", "mood", "cool", "hot", "fast", "slow", "easy"
]
industries_business_list = [
    "legal", "tax", "audit", "law", "med", "doc", "dentist", "health", "care", "clinic",
    "lab", "bio", "pharma", "green", "solar", "wind", "energy", "oil", "gas", "build",
    "const", "arch", "design", "art", "photo", "film", "music", "band", "dj", "sound",
    "radio", "news", "press", "media", "ad", "marketing", "sale", "shop", "store", "mall",
    "trade", "ship", "log", "cargo", "port", "rail", "auto", "flight", "aero", "space"
]
luxury_lifestyle_list = [
    "prive", "vogue", "mode", "glam", "chic", "rich", "wealth", "lush", "silk", "velvet",
    "gold", "pearl", "ruby", "jade", "yacht", "jet", "villa", "mansion", "suite", "spa",
    "wine", "club", "cigar", "watch", "jewelry", "furs", "pure", "rare", "limit", "icon",
    "fame", "glory", "grand", "noble", "royal", "queen", "king", "prince", "duke", "lord",
    "elite", "prime", "top", "zen", "soul", "mind", "yoga", "fit", "glow", "fresh"
]
short_and_emoji_list = [
    "hi", "yo", "me", "my", "go", "up", "on", "it", "do", "be",
    "we", "us", "if", "so", "ox", "id", "ai", "no", "yes", "ok",
    "the", "and", "one", "two", "ten", "pro", "get", "set", "run", "win",
    "🚀", "🔥", "💎", "👑", "💰", "⚡", "⭐", "🌈", "🌊", "🌍",
    "🍀", "🧿", "🤖", "👾", "👻", "🦄", "🦁", "🐼", "🍷", "🍕"
]

search_dict = {}
search_dict["common_english_words"] = common_english_words
search_dict["crypto_web3_list"] = crypto_web3_list
search_dict["tech_future_list"] = tech_future_list
search_dict["status_gaming_list"] = status_gaming_list
search_dict["lifestyle_business_list"] = lifestyle_business_list
search_dict["industries_business_list"] = industries_business_list
search_dict["luxury_lifestyle_list"] = luxury_lifestyle_list
search_dict["short_and_emoji_list"] = short_and_emoji_list

for key, value in search_dict.items():
    print("START: " + key)
    check_ens_list_expiration(key, value)