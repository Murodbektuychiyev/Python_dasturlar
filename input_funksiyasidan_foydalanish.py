# 22-dastur: input_funksiyasidan_foydalanish.py

ism = input("Ismingiz nima?")

print("Assalomu alaykum, " + ism)

# Ismingiz nima?(Ism kiritildi) Murodbek
# Assalomu alaykum, Murodbek

# -----------------------------------------------------------------------------

ism = input("Ismingiz nima?\n>>>")
print(f"Assalomu alaykum, {ism.title()}")

# Ismingiz nima?
# >>>Murodbek
# Assalomu alaykum, Murodbek
