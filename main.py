import curses


"""
Deixar isso aqui pra depois

def verificar_resolucao(y_min, x_min):
    if linhas < y_min or colunas < x_min:
        aviso = curses.newwin(0, 0)
"""


def menu():
    linhas_menu = 6
    colunas_menu = 20
    selecionado = 0
    opcoes = ['jogar', 'sair']
    
    menu = curses.newwin(linhas_menu, colunas_menu, (linhas-(linhas_menu-2))//2, (colunas-(colunas_menu-2))//2)
    menu.keypad(True)

            
    while True:
        menu.erase()
        for i, opcao in enumerate(opcoes):
            estilo = curses.A_STANDOUT if i == selecionado else curses.A_NORMAL
            menu.addstr(i+2, 1, opcao.center(colunas_menu-2), estilo)
        menu.box('|', '=')
        #menu.border('|', '|', '=', '=', 'x', 'x', 'x', 'x')
     
        entrada = menu.getch()
        match entrada:
            case curses.KEY_UP:
                selecionado = max(selecionado-1, 0)
            case curses.KEY_DOWN:
                selecionado = min(selecionado+1, len(opcoes)-1)
            case curses.KEY_ENTER | 10 | 13:
                #return selecionado
                break
    del menu
    
    return selecionado


def jogo():
    linhas_tela = 20
    colunas_tela = 65
    tela = curses.newwin(linhas_tela, colunas_tela, (linhas-(linhas_tela-2))//2, (colunas-(colunas_tela-2))//2)
    placar = curses.newwin(2, colunas_tela, linhas_tela+8, (colunas-(colunas_tela-2))//2)
    tela.keypad(True)
    tela.nodelay(True)
    pontuacao = 0
    tentativas = 0
    direcao = [0, -1]
    cords = {'y': linhas_tela//2, 'x': colunas_tela//2}

    while True:
        curses.napms(200)

        tela.erase()
        placar.erase()

        placar.addstr(0, 0, f'Pontuação:  {pontuacao}')
        placar.addstr(1, 0, f'Tentativas: {tentativas}')
        tela.box('|', '=')

        entrada = tela.getch()
        match entrada:
            case curses.KEY_UP:
                direcao = [-1, 0]
            case curses.KEY_DOWN:
                direcao = [+1, 0]
            case curses.KEY_LEFT:
                direcao = [0, -1]
            case curses.KEY_RIGHT:
                direcao = [0, +1]

        cords['y'] += direcao[0]
        cords['x'] += direcao[1]
        tela.addstr(cords['y'], cords['x'], '@')
        
        tela.refresh()
        placar.refresh()


def main(stdscr):
    curses.curs_set(0)

    global linhas, colunas
    linhas, colunas = stdscr.getmaxyx()
    
    selecionado = menu()
    match selecionado:
        case 0:
            stdscr.clear()
            stdscr.refresh()
            jogo()
        case 1:
            exit()


curses.wrapper(main)

