import sys

ukoly = []

def hlavni_menu(): 
    
    print('\nSprávce úkolů - Hlavní menu\n1. Přidat nový úkol\n2. Zobrazit všechny úkoly\n3. Odstranit úkol\n4. Konec programu')

    volba_akce = input ('\nVyberte možnost (1-4):')

    while True:
        if volba_akce == '1':
            pridat_ukol()
        elif volba_akce == '2':
            zobrazit_ukol()
        elif volba_akce == '3': 
            odstranit_ukol()
        elif volba_akce == '4':
            print ('\nKonec programu')
            sys.exit()
        else:
            print ('\nBylo zadáno nesprávné číslo akce. Zadejte prosím číslo akce znovu.')
            volba_akce = input ('Vyberte možnost (1-4):')

    return


def pridat_ukol():

    novy_ukol_nazev = input("\nZadejte název úkolu: ") 

    while True:
        
        if len(novy_ukol_nazev) >0:
            break
        else:
            print ('\nNebyl zadán název úkolu. Prosím, zapište jej.')
            novy_ukol_nazev = input("Zadejte název úkolu: ") 

    novy_ukol_popis = input ('Zadejte popis tohoto úkolu: ')

    while True:
        if len(novy_ukol_popis) >0:
            break
        else: 
            print ('\nNebyl zadán popis úkolu. Prosím, zapište jej.')
            novy_ukol_popis = input ('Zadejte popis úkolu: ')

    ukoly.append( novy_ukol_nazev + ': ' + novy_ukol_popis)

    print ('\nNový úkol ' + '"' + novy_ukol_nazev + '"' + ' byl přidán do seznamu úkolů.')

    hlavni_menu()

    return


def zobrazit_ukol():
    
    print ('\nSeznam úkolů:')
    for cislo_ukolu, polozka in enumerate(ukoly):
        print(f'{cislo_ukolu+1}. {polozka}')

    if ukoly:
        print ('')
    else:
        print ('Seznam úkolů je prázdný.')
   
    hlavni_menu()

    return
        

def odstranit_ukol():
   
    print("\nSeznam úkolů:")

    for index, polozka in enumerate(ukoly):
            print (f"{index + 1}. {polozka}") 

    if ukoly:
        print ('')
    else:
        print ('Seznam úkolů je prázdný.')
        hlavni_menu()
    
    while True:
        vybrat_ukol = input('Zadejte číslo úkolu, který chcete odstranit:')

        try:
            cislo_vyberu = int(vybrat_ukol)

            if 1 <= cislo_vyberu <= len(ukoly):
                odstraneny_ukol = ukoly.pop(cislo_vyberu - 1)
                print (f'Úkol č. {vybrat_ukol} byl odstraněn.')
                break
            else:
                print ('\nZadaný úkol neexistuje. Zadej číslo úkolu znovu.')

        except ValueError:
            print("\nNeplatné zadání. Zadejte prosím číslo úkolu, který chcete odstranit.")
                
    hlavni_menu()

    return


hlavni_menu()







