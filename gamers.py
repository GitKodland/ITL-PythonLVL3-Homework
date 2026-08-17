# Definizione della classe "Gamer"
# Compito 2. Aggiungi il campo nickname
# Compito 3. Aggiungi il campo email
class Gamer:
    def __init__(self, name, age, nickname, email):
        self.name = name
        self.age = age

        self.games = []

    def add_game(self, game):
        self.games.append(game)

    # Compito 4: Cambia il messaggio
    def introduce(self):
        print(f"Ciao, mi chiamo {self.name}, ho {self.age} anni.")


# Creazione di un'istanza della classe "Gamer"
gamer1 = Gamer("John", 14, "JohnForever", "john@gmail.com")

# Aggiunta di giochi
gamer1.add_game("Minecraft")
gamer1.add_game("Dota 2")

# Mini-presentazione del gamer
gamer1.introduce()

# Output dei giochi preferiti
print(f"{gamer1.name} ama questi giochi: {', '.join(gamer1.games)}")