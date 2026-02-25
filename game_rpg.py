from abc import ABC, abstractmethod

# No 5
class GameUnit(ABC):
    @abstractmethod
    def serang(self, target):
        pass

    @abstractmethod
    def info(self):
        pass


class Hero(GameUnit):
    def __init__(self, name, hp, attack_power):
        # 
        self.name = name
        self.__hp = hp  # encapsulated 
        self.attack_power = attack_power

    # Getter and setter
    def get_hp(self):
        return self.__hp

    def set_hp(self, nilai_baru):
        if nilai_baru < 0:
            self.__hp = 0 
        elif nilai_baru > 1000:
            print("[Sistem] Cheat terdeteksi! HP dimaksimalkan ke 1000.")
            self.__hp = 1000
        else:
            self.__hp = nilai_baru

    def serang(self, target):
        print(f"{self.name} menyerang {target} dengan serangan dasar!")

    def info(self):
        return f"Hero: {self.name}, HP: {self.get_hp()}, ATK: {self.attack_power}"

# Inheritance
class Mage(Hero):
    def __init__(self, name, hp, attack_power, mana):
     
        super().__init__(name, hp, attack_power)
        self.mana = mana

    
    def serang(self, target):
        print(f"{self.name} (Mage) merapal mantra es ke {target}! ")

    def info(self):
        return f"Hero: {self.name} [Mage], HP: {self.get_hp()}, Mana: {self.mana}"

class Archer(Hero):
    def serang(self, target):
        print(f"{self.name} (Archer) menembakkan panah ke {target}! ")

# 
print("="*40)
print("HASIL TUGAS ANALISIS 1 - 6 (OOP PYTHON)")
print("="*40)

# No 1-6
print("\nLatihan 1 & 2: Class & Constructor")
hero_dasar = Hero("Balmond", 200, 25)
print(f"character berhasil dibuat: {hero_dasar.info()}")

# No 3 Inheritance
print("\nLatihan 3: Inheritance")
eudora = Mage("Eudora", 100, 45, 150)
print(f"Mage mewarisi atribut Hero: {eudora.info()}")

# No 4
print("\nLatihan 4: Enkapsulasi")
print(f"Akses paksa hp via Name Mangling: {hero_dasar._Hero__hp}")
print("Mencoba set HP ke 5000 (Melebihi batas)...")
hero_dasar.set_hp(5000)
print(f"HP setelah divalidasi: {hero_dasar.get_hp()}")

# No 5 & 6
print("\nLatihan 5 & 6: Abstraksi & Polimorfisme")
pasukan = [
    Mage("Gord", 80, 50, 200),
    Archer("Miya", 120, 35),
    Hero("Zilong", 150, 40)
]

for unit in pasukan:
    unit.serang("Lord")

print("="*50)