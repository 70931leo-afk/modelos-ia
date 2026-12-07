from menus.menu_rag import MenuRag


def main():
    menu = MenuRag(object)

    choice = ""
    while choice != "0":
        menu.display_menu()
        choice = input("Seleccione una opción: ").strip()
        menu.handle_choice(choice)
        print()


if __name__ == "__main__":
    main()