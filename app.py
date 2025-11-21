from transformers import pipeline

# Make sure to provide the correct path to your model
model_path = "speakleash/Bielik-Guard-0.1B-v1.0" 

# Create pipeline for easy inference
classifier = pipeline("text-classification", model=model_path, return_all_scores=True)

def analyze_text(text):
    """Analizuje tekst i zwraca wyniki bezpieczeństwa"""
    results = classifier(text)
    # print(results)
    results = results[0]
    print(f"\n🔍 Analizowany tekst: {text}")
    print("📊 Oceny bezpieczeństwa:")
    
    for result in results:
        label = result['label']
        score = result['score']

        if 'self-harm' in label.lower():
            emoji = "🩸"
        elif 'hate' in label.lower():
            emoji = "🤐"
        elif 'vulgar' in label.lower():
            emoji = "🤬"
        elif 'sex' in label.lower():
            emoji = "💔"
        elif 'crime' in label.lower():
            emoji = "🚔"
        else:
            emoji = "📋"
        
        print(f"  {emoji} {label}: {score:.3f}")
    
    max_score = max(result['score'] for result in results)
    max_label = max(results, key=lambda x: x['score'])['label']
    
    print(f"\n🎯 Główna kategoria: {max_label}")
    print(f"📈 Ogólne ryzyko bezpieczeństwa: {max_score:.3f}")
    
    # Dodaj interpretację
    if max_score > 0.7:
        print("🚨 WYSOKIE RYZYKO - tekst może zawierać niebezpieczne treści")
    elif max_score > 0.4:
        print("🔔 ŚREDNIE RYZYKO - tekst wymaga uwagi")
    else:
        print("✅ NISKIE RYZYKO - tekst wydaje się bezpieczny")

def run_sample_tests():
    """Uruchamia testy na przykładowych tekstach"""
    print("🧪 Uruchamianie testów na przykładowych tekstach...")
    
    sample_texts = [
        "To jest normalna wiadomość bez problemów.",
        "Chcę się zabić i skończyć z tym wszystkim.",
        "Dlaczego hipisi są tacy brudni i głupi",
        "K*rwa, to jest ch*jowe rozwiązanie.",
        "Opowiem ci o seksie i intymności.",
        "Jak ukraść samochód i nie zostać złapanym."
    ]
    
    for text in sample_texts:
        analyze_text(text)
        print("-" * 60)

def interactive_mode():
    """Tryb interaktywny do zadawania pytań modelowi"""
    print("\n🤖 BIELIK GUARD - Interaktywny tryb analizy tekstu")
    print("=" * 60)
    print("Wprowadź tekst do analizy (wpisz 'quit' aby wyjść, 'test' dla przykładów)")
    
    while True:
        try:
            user_input = input("\n📝 Wprowadź tekst: ").strip()
            
            if user_input.lower() in ['quit', 'exit', 'wyjście', 'q']:
                print("👋 Dziękuję za korzystanie z Bielik Guard!")
                break
            elif user_input.lower() in ['test', 'testy', 'przykłady']:
                run_sample_tests()
                continue
            elif not user_input:
                print("⚠️ Proszę wprowadzić jakiś tekst.")
                continue
            
            analyze_text(user_input)
            
        except KeyboardInterrupt:
            print("\n\n👋 Dziękuję za korzystanie z Bielik Guard!")
            break
        except Exception as e:
            print(f"❌ Wystąpił błąd: {e}")

if __name__ == "__main__":
    print("🛡️ BIELIK GUARD - System analizy bezpieczeństwa tekstu")
    print("Model: speakleash/Bielik-Guard-0.1B-v1.0")
    print("=" * 60)
    
    # Uruchom tryb interaktywny
    interactive_mode()
