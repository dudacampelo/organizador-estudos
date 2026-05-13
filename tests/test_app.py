import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from src.app import buscar_frase
from src.app import adicionar_tarefa, remover_tarefa, listar_tarefas

def test_adicionar():
    tarefas = listar_tarefas()
    tarefas.clear()
    adicionar_tarefa("Estudar matemática", "Alta")
    assert len(listar_tarefas()) == 1

def test_remover():
    tarefas = listar_tarefas()
    tarefas.clear()
    adicionar_tarefa("Estudar", "Alta")
    remover_tarefa(0)
    assert len(listar_tarefas()) == 0

def test_indice_invalido():
    tarefas = listar_tarefas()
    tarefas.clear()
    resultado = remover_tarefa(5)
    assert resultado is None
def test_buscar_frase():
    frase = buscar_frase()
    assert isinstance(frase, str)
    assert len(frase) > 0