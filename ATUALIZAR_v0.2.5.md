# CronogramaObras Cloud v0.2.5 — Menu lateral fixo

## O que mudou
- Menu do lado esquerdo permanentemente aberto em computadores; removidas as setas de recolher/expandir.
- Sem alterar opções, cores, ícones, tarefas, documentos ou dados do banco.
- Em celulares e janelas estreitas, o Streamlit mantém a opção de abrir e fechar para não bloquear a tela.

## Como atualizar a versão 0.2.4
1. Faça o backup do empreendimento pela aba **Backups**.
2. Substitua **app.py** na raiz do repositório GitHub.
3. Substitua **requirements.txt** na raiz do repositório para instalar Streamlit 1.59 ou superior (menor que 2).
4. Reinicie/reimplante o Streamlit e recarregue o navegador (Ctrl+F5).
5. Confirme na barra lateral a identificação **Versão 0.2.5 · Menu lateral fixo** e a ausência do botão `«`.

**Banco de dados:** não executar SQL. A alteração é apenas na interface e na dependência do Streamlit. Dados e documentos são preservados.

## Se ainda aparecer a seta
Confira no log de inicialização do Streamlit se o pacote `streamlit` está na versão 1.59 ou superior, verifique se `requirements.txt` e `app.py` foram atualizados no mesmo repositório/branch e reinicie a aplicação. Em dispositivos móveis o Streamlit permite recolher o painel por motivos de usabilidade.
