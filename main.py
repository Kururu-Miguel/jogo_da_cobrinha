import curses


def main(stdscr):
    curses.curs_set(0)

    linhas, colunas = stdscr.getmaxyx()
    stdscr.clear()
    
    linhas_menu = 6
    colunas_menu = 20
    menu = curses.newwin(linhas_menu, colunas_menu, (linhas-(linhas_menu-2))//2, (colunas-(colunas_menu-2))//2)
    #menu.border('|', '|', '=', '=', 'x', 'x', 'x', 'x')
    selecionado = 0

    while True:
        menu.keypad(True)

        opcoes = ['jogar', 'sair']
                
        menu.erase()
        for i, opcao in enumerate(opcoes):
            estilo = curses.A_STANDOUT if i == selecionado else curses.A_NORMAL
            menu.addstr(i+2, 1, opcao.center(colunas_menu-2), estilo)
        menu.box('|', '=')
     
        entrada = menu.getch()
        match entrada:
            case curses.KEY_UP:
                selecionado = max(selecionado-1, 0)
            case curses.KEY_DOWN:
                selecionado = min(selecionado+1, len(opcoes)-1)
            case curses.KEY_ENTER | 10 | 13:
                match selecionado:
                    case 1:
                        exit()
        menu.refresh()

curses.wrapper(main)
