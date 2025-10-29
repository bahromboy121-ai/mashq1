def super_matematika(ifoda):
    try:
        natija = eval(ifoda)
        return f"Natija: {natija}"
    except Exception as e:
        return f"Xatolik: {str(e)}"

print("Super Matematika botiga xush kelibsiz!")
print("Matematik ifodani kiriting (chiqish uchun 'exit' deb yozing):")

while True:
    foydalanuvchi_kiritgan = input(">>> ")
    if foydalanuvchi_kiritgan.lower() == 'exit':
        print("Dasturdan chiqish amalga oshirildi. Xayr!")
        break
    print(super_matematika(foydalanuvchi_kiritgan))
