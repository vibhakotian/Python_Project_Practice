from pokemon import get_pokemon
from display import display_profile,display_compare

def main():
    name=input("Enter the name of your favoraite pokemon: ").strip().lower()
    name2=input("Enter the name of your favoraite pokemon: ").strip().lower()
    data=get_pokemon(name)
    data2=get_pokemon(name2)
    if data is None:
        print("sorry buddy its seems the info for this pokemon dosent exist")
        return 
    else:
        display_profile(data)
        display_compare(data,data2)
       
        
        


if __name__ =="__main__":
    main()