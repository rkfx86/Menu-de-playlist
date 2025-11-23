# projeto python
import os


def limpar():
    os.system("cls" if os.name == "nt" else "clear")


def menu():
    limpar()
    while True:
       print("===bem vindo ao seu menu===")
       print("1-Playlist de Metal em geral")
       print("2-Playlist do Avenged Sevenfold")
       print("3-Playlist de Bullet For My Valentine")
       print("4-Sair do menu")
       
       escolha = input('Escolha uma opcao: ')
       
       limpar()
       match escolha:
           case "1":
               print('Sua playlist de Metal')
               print('https://www.youtube.com/results?search_query=metal+playlist+mix')
               c = input('\nENTER para voltar ao menu: ')
               limpar()
           case "2":
               print('Sua playlist do Avenged')
               print('https://www.youtube.com/results?search_query=avenged+sevenfold+playlist')
               b = input('\nENTER para voltar ao menu: ')
               limpar()
           case "3":
               print('Sua playlist de Bullet')
               print('https://www.youtube.com/results?search_query=bullet+for+my+valentine+playlist')
               a = input('\nENTER para voltar ao menu: ')
               limpar()
           case "4":
               print('Saindo....')
               break   
               limpar()
           case _:
               print('escolha uma opcao valida')
               d = input('\nENTER para voltar ao menu: ')
               limpar()


limpar()
ENTER = input("\nENTER para entrar no menu: ")
menu()












