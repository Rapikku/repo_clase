
import json
import os 

def todos_pokemon():
    directorio = os.path.dirname(__file__)
    ruta = os.path.join(directorio, "..", "data", "pokemons.json")
    with open(ruta, "r", encoding="utf-8") as p:
        pokemons = json.load(p)
    
    for pokemon in pokemons["pokemon"]:
        for clave, valor in pokemon.items():
            print(f"{clave} : {valor}")
        print('='* 50)

def num_10():
    directorio = os.path.dirname(__file__)
    ruta = os.path.join(directorio, "..", "data", "pokemons.json")
    with open(ruta, "r", encoding="utf-8") as p:
        pokemons = json.load(p)
    
    print("el pokemon nº 10 es:")
    for pokemon in pokemons["pokemon"]:
        for clave, valor in pokemon.items():
            if pokemon['id']==10:
                print(f"{clave} : {valor}")
    print('='* 50)

def pokemonmaspesado():
    directorio = os.path.dirname(__file__)
    ruta = os.path.join(directorio, "..", "data", "pokemons.json")
    with open(ruta, "r", encoding="utf-8") as p:
        pokemons = json.load(p)
    
    
    if "pokemon" in pokemons:
        lista = pokemons["pokemon"]
    else:
        lista = pokemons
    
    mas_pesado = lista[0]
    for pokemon in lista:
        if pokemon["weight"] > mas_pesado["weight"]:
            mas_pesado = pokemon
    
    
    print("El pokemon más pesado es:")
    print(f"Nombre: {mas_pesado['name']}")
    print(f"Peso: {mas_pesado['weight']} kg")
    print('=' * 50)

def pokemonmasligero():
    directorio = os.path.dirname(__file__)
    ruta = os.path.join(directorio, "..", "data", "pokemons.json")
    with open(ruta, "r", encoding="utf-8") as p:
        pokemons = json.load(p)
    
    
    if "pokemon" in pokemons:
        lista = pokemons["pokemon"]
    else:
        lista = pokemons
    
    mas_ligero = lista[0]
    for pokemon in lista:
        if pokemon["weight"] < mas_ligero["weight"]:
            mas_pesado = pokemon
    
    
    print("El pokemon más ligero es:")
    print(f"Nombre: {mas_ligero['name']}")
    print(f"Peso: {mas_pesado['weight']} kg")
    print('=' * 50)

def pokemon_con_mas_evoluciones():
    directorio = os.path.dirname(__file__)
    ruta = os.path.join(directorio, "..", "data", "pokemons.json")
    with open(ruta, "r", encoding="utf-8") as p:
        data = json.load(p)
    
    if "pokemon" in data:
        pokemons = data["pokemon"]
    else:
        pokemons = data

   
    campo_evo = "next_evolution"   
    
    mas_evo = None
    max_cantidad = -1
    
    for p in pokemons:
        evo_lista = p.get(campo_evo, [])
        cantidad = len(evo_lista)
        if cantidad > max_cantidad:
            max_cantidad = cantidad
            mas_evo = p
    
    if mas_evo:
        print(f"Pokémon con más evoluciones: {mas_evo['name']} → {max_cantidad} evoluciones")
    else:
        print(f"No se encontró el campo '{campo_evo}'. Los campos disponibles son: {list(pokemons[0].keys())}")
def pokemon_con_menos_evoluciones():
    directorio = os.path.dirname(__file__)
    ruta = os.path.join(directorio, "..", "data", "pokemons.json")
    with open(ruta, "r", encoding="utf-8") as p:
        data = json.load(p)
    
    if "pokemon" in data:
        pokemons = data["pokemon"]
    else:
        pokemons = data

    campo_evo = "next_evolution"
    
    menos_evo = None
    min_cantidad = float('inf')  
    
    for p in pokemons:
        evo_lista = p.get(campo_evo, [])
        cantidad = len(evo_lista)
        if cantidad < min_cantidad:
            min_cantidad = cantidad
            menos_evo = p
    
  
    print(f"Pokémon con MENOS evoluciones: {menos_evo['name']} con {min_cantidad} evoluciones")

def pokemon_con_mas_debilidades():
    directorio = os.path.dirname(__file__)
    ruta = os.path.join(directorio, "..", "data", "pokemons.json")
    with open(ruta, "r", encoding="utf-8") as p:
        data = json.load(p)
    
    if "pokemon" in data:
        pokemons = data["pokemon"]
    else:
        pokemons = data

    campo_deb = "weaknesses"
    
    mas_deb = None
    max_cantidad = -1
    
    for p in pokemons:
        deb_lista = p.get(campo_deb, [])
        cantidad = len(deb_lista)
        if cantidad > max_cantidad:
            max_cantidad = cantidad
            mas_deb = p
    
    if mas_deb:
        print(f"Pokémon con más debilidades: {mas_deb['name']} con {max_cantidad} debilidades")
        print(f"Debilidades: {', '.join(mas_deb.get(campo_deb, []))}")
    else:
        print(f"No se encontró el campo '{campo_deb}'. Campos disponibles: {list(pokemons[0].keys())}")

def main():
    #todos_pokemon()
    #num_10()
    #pokemonmaspesado()
    #pokemonmasligero()
    #pokemon_con_mas_evoluciones()
    #pokemon_con_menos_evoluciones()
    pokemon_con_mas_debilidades()


if (__name__== "__main__"):
    main()