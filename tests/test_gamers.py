import pytest
from gamers import Gamer


def test_Task_1_name_and_age_check():
    gamer = Gamer("John", 14, "JohnForever", "john@gmail.com")
    assert hasattr(gamer, 'name'), "Il compito 1 non è stato completato. La classe 'Gamer' non contiene l'attributo 'name'"
    assert hasattr(gamer, 'age'), "Il compito 1 non è stato completato. La classe 'Gamer' non contiene l'attributo 'age'"


def test_Task_2_add_nickname():
    gamer = Gamer("John", 14, "JohnForever", "john@gmail.com")
    assert hasattr(gamer, 'nickname'), "Il compito 2 non è stato completato. La classe 'Gamer' non contiene l'attributo 'nickname'"


def test_Task_3_add_email():
    gamer = Gamer("John", 14, "JohnForever", "john@gmail.com")
    assert hasattr(gamer, 'email'), "Il compito 3 non è stato completato. La classe 'Gamer' non contiene l'attributo 'email'"


def test_Task_4_change_message(capsys):
    gamer = Gamer("John", 14, "JohnForever", "john@gmail.com")
    gamer.introduce()
    captured = capsys.readouterr()
    expected_output = "Ciao, mi chiamo John, ho 14 anni."
    assert expected_output in captured.out, f"Il compito 4 non è stato completato. Messaggio previsto: {expected_output}, Quello che abbiamo ottenuto è: {captured.out}"


if __name__ == "__main__":
    pytest.main(["-v"])