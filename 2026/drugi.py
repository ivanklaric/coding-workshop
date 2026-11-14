import random
 
print('Dobro dosli u pogadjanje brojeva!')
print('Zamisli jedan broj od 1 do 1000.')
 
algoritam_je_pogodio = False
broj_pokusaja = 1
minimum = 1
maximum = 1000000
 
while not algoritam_je_pogodio:
    print(f'{broj_pokusaja}. pokusaj')
    pogodjeni_broj = (maximum+minimum)//2
    print(f'Algoritam pogadja {pogodjeni_broj}.')
    rezultat = input('Je li tvoj zamisljeni broj "veci", "manji" ili "jednak"? ')
    if rezultat == 'veci':
        minimum = pogodjeni_broj
    elif rezultat == 'manji':
        maximum = pogodjeni_broj
    elif rezultat == 'jednak':
        print('Algoritam je pogodio!')
        break
    else:
        print('Nevaljani odgovor!')
        broj_pokusaja -= 1
    broj_pokusaja += 1