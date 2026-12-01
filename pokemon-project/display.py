def display_profile(data):
    types=[entry["type"]["name"] for entry in data["types"]]
    abilities=[entry["ability"]["name"] for entry in data["abilities"]]
    stats={entry["stat"]["name"]:entry["base_stat"] for entry in data["stats"]}
       
    print("""
    ================================
           POKEMON PROFILE
    ================================
    
    """)
    print(f"Name       : {(data['name']).capitalize()}")
    print(f"ID         :    {data['id']}")
    print(f"Height     : {data['height']/10:.1f} m")
    print(f"Weight     : {data['weight']/10:.1f} kg")
    print(f"Types      :{','.join( t.capitalize() for t in types)}")
    print(f"Abilities  :{','.join(a.capitalize() for a in abilities)}")
    print("""
    BASE STATS
    --------------------------------
    
    """)
    for stat,value in stats.items():
        print(f"{stat.replace('-',' ').title():<17}:{value}")

def stats_info(data):
    stats={entry["stat"]["name"]:entry["base_stat"]
               for entry in data["stats"]
               }
    return stats

def display_compare(data1,data2):
    stats1=stats_info(data1)
    stats2=stats_info(data2)
    total1=0
    total2=0
    winner=' '
    print(f"{'Stat':<20}{data1['name'].capitalize():<15}{data2['name'].capitalize():<15} Winner")
    for stat in stats1:
        total1+=stats1[stat]
        total2+=stats2[stat]
        
        if stats1[stat]>stats2[stat]:
            winner=data1['name'].capitalize()
        elif stats2[stat]>stats1[stat]:
            winner=data2['name'].capitalize()
        else:
            winner='Tie'

        print(f"{stat.replace('-',' ').title():<20}{stats1[stat]:<15}{stats2[stat]:<15}{winner}")
    if total1>total2:
        winner=data1['name']
    elif total2>total1:
        winner=data2['name']
    else:
        winner='Tie'
    print(f"{'TOTAL':<20}{total1:<15}{total2:<15}{winner}")
