#Del A

#lista med dictionary
people = [ 
{'name': 'Siv', 'age': 60, 'city': 'Västerås'},
{'name': 'Ylva', 'age': 55, 'city': 'Umeå'},
{'name': 'Hans', 'age': 80, 'city': 'Gävle'},
{'name': 'Gus', 'age': 45, 'city': 'Örebro'},
{'name': 'Alfred', 'age': 75, 'city': 'Kiruna'},
]

print('\n-- Det finns 5 personer i listan --')


def sök_person(people, sökord): #funktion som hittar person i listan och lägger till den i en ny lista
    sök_resultat = []
    sökord = sökord.lower()

    for p in people:

        if (sökord in p['name'].lower() or
            sökord in p['city'].lower() or
            sökord == str(p['age'])):

            sök_resultat.append(p)

    return sök_resultat


vem = input('Vem vill du söka efter? ')
träff = sök_person(people, vem)

if träff:
    print(f'\n-- Hittade {len(träff)} personer: --')
    
    for person in träff:
        print(f'{person['name']}, {person['age']}, {person['city']}')

else:
    print(f"Tyvärr, '{vem}' hittades inte.")



def add_person(people): #funktion som låter användaren lägga till en person i listan
    print('\n-- Lägg till en ny person --')
    namn = input('Namn: ')


    while True:
        try:
            ålder = int(input('Ålder: '))
            break
        except ValueError:
            print('Du måste ange en siffra')
    
    
    stad = input('Stad:')

    ny_person = {'name': namn, 'age': ålder, 'city': stad}
    people.append(ny_person)

    return print('Personen är registrerad!')

add_person(people)
        


def radera_person(people): #funktion som låter användaren ta bort en person i listan
    vem = input('Vem vill du ta bort? ').lower()
    hittad = False

    for p in people[:]:
        if p['name'].lower() == vem:
            people.remove(p)
            print(f"{p['name']} har raderats.")
            hittad = True
            break
    
    if not hittad:
        print('Personen finns inte i listan.')
   
radera_person(people)


def visa_alla(): #funktion som visar hela listan
    print('\n-- Uppdaterad lista: --')
    for p in people:
        print(f"{p['name']}, {p['age']}, {p['city']}")

visa_alla()


def medel_ålder(people): #funktion som räknar ut medelåldern på personerna i listan
    age_list = [p['age'] for p in people]

    medel_age = sum(age_list) / len(age_list)
    medel_age = int(medel_age)

    print(f"\n-- Medelåldern är {medel_age} år. --")

medel_ålder(people)


def längst_namn(people): #funktion som letar efter personer med långt namn i listan
    hittad = False
    print('\n-- Personer med långa namn --')

    for p in people:
        if len(p['name']) > 5:
            print(f"{p['name']} ({len(p['name'])} bokstäver)")
            hittad = True
    
    if not hittad:
        print('Ingen med ett så långt namn finns i listan.')

längst_namn(people)


