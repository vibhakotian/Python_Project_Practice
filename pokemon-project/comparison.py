def stats_info(data):
    stats={entry["stat"]["name"]:entry["base_stat"]
               for entry in data["stats"]
               }
    return stats

def compare_pokemon(data1,data2):
    stats1=stats_info(data1)
    stats2=stats_info(data2)
    result={}
    total1=sum(stats1.values())
    total2=sum(stats2.values())
    result["pokemon1"]=data1["name"]
    result["pokemon2"]=data2["name"]
    result["total1"]=total1
    result["total2"]=total2
  
    stats={}
    for stat in stats1:
        if stats1[stat]>stats2[stat]:
            winner= data1['name']
        elif stats1[stat]<stats2[stat]:
            winner=data2['name']
        else:
            winner='Tie'
        stats[stat]={"value1":stats1[stat],"value2":stats2[stat],"winner":winner}
    result["stats"]=stats
    result["overall_winner"]=''
    if total1 > total2:
        result["overall_winner"] = data1["name"]
    elif total2 > total1:
        result["overall_winner"] = data2["name"]
    else:
        result["overall_winner"] = "Tie"

    result["poke1img"]=data1['sprites']['front_default']
    result["poke2img"]=data2['sprites']['front_default']

            
    return result
    

