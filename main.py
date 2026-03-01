import time
from bot_handler import bot, send_to_channel, create_keyboard
from card_generator import generate_amex
from bin_lookup import fetch_bin_info
from formatter import format_amex_message

def main():
    print("🚀 Bot encendido")
    
    seen_cards = set()
    
    try:
        while True:
            try:
                card_number = generate_amex()
                if card_number in seen_cards:
                    continue
                seen_cards.add(card_number)
                
                bin_info = fetch_bin_info(card_number)
                if not bin_info:
                    continue
                    
                if "american express" not in bin_info['scheme'].lower():
                    continue
                    
                message = format_amex_message(card_number, bin_info)
                if not message:
                    continue
                
                keyboard = create_keyboard()
                send_to_channel(message, keyboard)
                
                time.sleep(30)
                
            except KeyboardInterrupt:
                break
            except Exception as e:
                print(f"⚠️ Error: {e}")
                time.sleep(60)
                
    except KeyboardInterrupt:
        print("🛑 Bot apagado")
    except Exception as e:
        print(f"❌ Error crítico: {e}")

if __name__ == "__main__":
    main()