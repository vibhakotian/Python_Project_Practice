from pokemon import get_pokemon,get_types
from unittest.mock import patch
import pytest 
@pytest.mark.parametrize(
        "name,expected",
        [
            ("pikachu",["electric"]),
            ("bulbasaur",["grass","poison"]),
            ("charmander",["fire"]),
            ("squirtle", ["water"]),
            ("gengar", ["ghost", "poison"])
            
        ]
)
def test_get_types(name,expected):
    assert get_types(name)==expected

def test_get_pokemon():
    pokemon=get_pokemon('pikachu')
    assert pokemon is not None
    assert pokemon['name']=='pikachu'



def test_invalid_pokemon():
    pokemon=get_pokemon('jhbfhe')
    assert pokemon is None

@patch("pokemon.requests.get")
def test_get_pokemon_sucess_mocked(mock_get):
    mock_get.return_value.status_code=200
    mock_get.return_value.json.return_value={
        "name":"pikachu",
        "id":25
    }
    pokemon=get_pokemon("pikachu")
    assert pokemon["name"]=="pikachu"
    assert pokemon["id"]==25

@patch ("pokemon.requests.get")
def test_get_pokemon_not_found_mocked(mock_get):
    mock_get.return_value.status_code=404
    mock_get.return_value.json.return_value={
        "name":"pikachu",
        "id":25
    }
    pokemon=get_pokemon("jfbbdsbhb")
    assert pokemon is None 

    

