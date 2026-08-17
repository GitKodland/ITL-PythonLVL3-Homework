# Informazioni sui gamer
Ciao. Stiamo costruendo una piattaforma per il gaming online e abbiamo bisogno di aiuto per archiviare, elaborare e utilizzare le informazioni sui nostri gamer. Quest'anno ti affideremo alcuni compiti da realizzare; questo qui è il primo. Non dimenticare di guardare il file README.md ogni volta - in esso troverai requisiti dettagliati e suggerimenti!

## COMPITO 1. Perfezionamento della classe Gamer e implementazione dello strumento per aggiungere i dati degli utenti
Abbiamo già creato la classe Gamer. Ci permetterà di elaborare le seguenti informazioni sugli utenti: nome, età e giochi preferiti. Queste informazioni verranno visualizzate come una piccola presentazione ordinata, permettendo al gamer di fare nuovi amici! Tuttavia, c'è un problema - abbiamo dimenticato di aggiungere i campi per il nickname del gamer e l'email... Puoi aiutare il nostro team con questo compito? Se sì, ecco la lista di controllo del compito e alcuni suggerimenti!


### Lista di controllo COMPITO 1
 - [ ] Migliora la classe Gamer - aggiungi i campi **nickname** ed **email**
 - [ ] Modifica il messaggio della mini-presentazione per includere i nuovi dati
 - [ ] Testa il codice con il **test Pytest** che abbiamo preparato per assicurarti che il codice soddisfi la nostra richiesta!

## Informazioni sui test

### Test Pytest
Abbiamo scritto dei test che controllano automaticamente la conformità del codice:
-   `test_Task_1_name_and_age_check`: Verifichiamo che la classe "Gamer" abbia ancora gli attributi "name" e "age".
-   `test_Task_2_add_nickname`: Verifichiamo che l'attributo "nickname" sia stato aggiunto alla classe "Gamer".
-   `test_Task_3_add_email`: Verifichiamo che l'attributo "email" sia stato aggiunto alla classe "Gamer".
-   `test_Task_4_change_message`: Testa l'output delle informazioni per la mini-presentazione del gamer.

## Suggerimenti

### Classi Python

#### 1. Definizione di una classe:
```python
class NomeClasse:
    def __init__(self, parametri):
        # Costruttore della classe
        self.campo1 = valore1
        self.campo2 = valore2
        # ...

    def metodo(self, parametri):
        # Definizione del metodo
        # ...

# Esempio:
class Animale:
    def __init__(self, nome, eta):
        self.nome = nome
        self.eta = eta

    def presentati(self):
        print(f"Ciao, mi chiamo {self.nome} e ho {self.eta} anni.")
```
#### 2. Creazione di istanze di classi:
```python
# Creazione di un'istanza della classe
oggetto = NomeClasse(argomenti)

# Esempio:
gatto = Animale("Melvin", 3)
```
#### 3. Aggiunta di campi a una classe:
```python
# Aggiunta di nuovi campi a una classe
tuoOggetto.nuovoCampo = valore

# Esempio:
gatto.colore = "arancione"
```
#### 4. Utilizzo di una classe in un progetto:
```python
# Utilizzo di metodi e campi di una classe
tuoOggetto.metodo(argomenti) 
valore = tuoOggetto.campo

# Esempio:
gatto.presentati()
print(gatto.colore)
```