from pokemon import get_pokemon
from comparison import compare_pokemon

def test_compares():
    pokemon=get_pokemon('pikachu')
    pokemon2=get_pokemon('bulbasaur')
    result =compare_pokemon(pokemon,pokemon2)
    assert result["pokemon1"]=="pikachu"
    assert result["pokemon2"]=="bulbasaur"
    assert len(result["stats"])== 6
    assert result["total1"]==sum(
        stat["value1"] for stat in result["stats"].values()
    )
    for stat in result["stats"].values():
        assert stat["winner"] in ["pikachu","bulbasaur","Tie"]

