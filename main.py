import curses, json, os, random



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
        menu.box()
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
    tela = curses.newwin(linhas_tela, colunas_tela,
                         (linhas-(linhas_tela-2))//2, (colunas-(colunas_tela-2))//2)
    placar = curses.newwin(2, colunas_tela, linhas_tela+8, (colunas-(colunas_tela-2))//2)
    tela.keypad(True)
    tela.nodelay(True)
    pontuacao = 0
    tentativas = 1
    direcao = [0, -1]
    cords_player = {'y': linhas_tela//2, 
                    'x': colunas_tela//2}
    cords_maca = {'y': random.randint(1, 18),
                  'x': random.randint(1, 63)}
    macas = 0
    ultima_cords = []
    #ultima_cords.extend(' ' * 1216)

    while True:
        curses.napms(200)

        tela.erase()
        placar.erase()

        entrada = tela.getch()
        match entrada:
            case curses.KEY_UP    if direcao != [1, 0]:  direcao = [-1, 0]
            case curses.KEY_DOWN  if direcao != [-1, 0]: direcao = [1, 0]
            case curses.KEY_LEFT  if direcao != [0, 1]:  direcao = [0, -1]
            case curses.KEY_RIGHT if direcao != [0, -1]: direcao = [0, 1]
        
        ultima_cords.append({'y': cords_player['y'],
                             'x': cords_player['x']})

        cords_player['y'] += direcao[0]
        cords_player['x'] += direcao[1]
        
        if cords_player['y'] in [0, 19] or cords_player['x'] in [0, 64]:
            del tela, placar
            return pontuacao, tentativas
        if cords_player == cords_maca:
            while True:
                cords_maca = {'y': random.randint(1, 18),
                              'x': random.randint(1, 63)}
                if cords_maca not in ultima_cords:
                    break
            macas += 1
            pontuacao += 100
        elif len(ultima_cords) > macas:
            ultima_cords.pop(0)
        if cords_player in ultima_cords:
            del tela, placar
            return pontuacao, tentativas


        for i in ultima_cords:
            tela.addstr(i['y'], i['x'], '#')
        placar.addstr(0, 0, f'Pontuação:  {pontuacao}')
        placar.addstr(1, 0, f'Tentativas: {tentativas}')
        tela.addstr(cords_maca['y'], cords_maca['x'], '.')
        tela.addstr(cords_player['y'], cords_player['x'], '@', curses.A_BOLD)
        tela.box()
                
        tela.refresh()
        placar.refresh()


def fim_de_jogo(pontuacao, tentativas):
    linhas_tela_final = 20
    colunas_tela_final = 26
    tela_final = curses.newwin(linhas_tela_final, colunas_tela_final,
                               (linhas-(linhas_tela_final-2))//2, (colunas-(colunas_tela_final-2))//2)
    
    tela_final.addstr(1, 2, 'Fim de Jogo!'.center(22, ' '))
    tela_final.addstr(3, 2, f'Pontuação{str(pontuacao).rjust(13, '.')}')
    tela_final.addstr(4, 2, f'Tentativas{str(tentativas).rjust(12, '.')}')
    tela_final.addstr(5, 2, f'Total{str(pontuacao//tentativas).rjust(17, '.')}')
    tela_final.addstr(7, 2, 'Placar'.center(22, ' '))
    
    for indice, (nome, pontuacao) in enumerate(pontuacoes.items()):
        tela_final.addstr(9 + indice, 2, f'{str(indice+1).ljust(3, '.')}{nome.ljust(11, '.')}{str(pontuacao).rjust(8, '.')}')

    tela_final.box()
    tela_final.getch()


def salvar(nome_arquivo, dados):
    dir = os.path.dirname(__file__)
    with open(os.path.join(dir, nome_arquivo), 'w') as f:
        json.dump(dados, f, ensure_ascii=False, indent=4)


def carregar(nome_arquivo):
    dir = os.path.dirname(__file__)
    with open(os.path.join(dir, nome_arquivo), 'r') as f:
        dados = json.load(f)
    return dados


def main(stdscr):
    curses.curs_set(0)

    global linhas, colunas, pontuacoes
    linhas, colunas = stdscr.getmaxyx()

    try:
        pontuacoes = carregar('scores.json')
    except Exception:
        pontuacoes = {'Kururu': 99999999}

    while True:
        selecionado = menu()
        match selecionado:
            case 0:
                stdscr.clear()
                stdscr.refresh()
                pontuacao, tentativas = jogo()
                stdscr.clear()
                stdscr.refresh()
                fim_de_jogo(pontuacao, tentativas)
            case 1:
                break

        stdscr.clear()
        stdscr.refresh()

if __name__ == '__main__':
    try:
        curses.wrapper(main)
    except KeyboardInterrupt:
        exit()
