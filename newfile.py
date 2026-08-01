from deep_translator import GoogleTranslator

print("=== Language Translation Tool ===")

text = input("Enter text: ")
source = input("Source language (e.g. en, bn, hi): ")
target = input("Target language (e.g. bn, en, hi): ")

translated = GoogleTranslator(source=source, target=target).translate(text)

print("\nTranslated Text:")
print(translated)