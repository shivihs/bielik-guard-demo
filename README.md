# 🦅 Bielik Guard (Sójka) — szybki start (Google Cloud Shell)

**Sójka (Bielik Guard v0.1)** — polski model klasyfikacji bezpieczeństwa treści (multilabel), oparty na polskiej RoBercie.  
Wykrywa ryzykowne treści: przemoc, autodestrukcja, toksyczność, NSFW i inne.  

📦 **Model**: https://huggingface.co/speakleash/Bielik-Guard-0.1B-v1.0  
🔗 **Demo**: https://guard.bielik.ai

---

## Instalacja w Google Cloud Shell

### 1. Utwórz środowisko wirtualne
```bash
python3 -m venv .sojka_env
source .sojka_env/bin/activate
```

### 2. Zainstaluj PyTorch (wersja CPU)
```bash
pip install --no-cache-dir torch --index-url https://download.pytorch.org/whl/cpu
```

### 3. Zainstaluj Transformers
```bash
pip install --no-cache-dir transformers
```

### 4. Uruchom aplikację
```bash
python3 app.py
```

**Aplikacja zapyta o token Hugging Face** — wpisz token typu Read.

---

## 🔧 Rozwiązywanie problemów

Jeśli występują błędy instalacji, sprawdź miejsce na dysku i wyczyść cache:
```bash
# Sprawdź wolne miejsce
df -h | grep home

# Wyczyść cache
rm -rf ~/.cache/pip
rm -rf ~/.cache/*
```

---

## 🧹 Usunięcie środowiska
```bash
deactivate
rm -rf .sojka_env
```