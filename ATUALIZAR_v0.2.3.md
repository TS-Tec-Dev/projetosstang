# CronogramaObras Cloud v0.2.3 — Barra superior removida

**Problema:** a barra nativa do Streamlit (Share, favoritos, edição e menu) ocupa a faixa acima do cabeçalho do empreendimento.

**Solução:** ocultar a barra nativa com CSS, zerar a altura do cabeçalho do Streamlit e ajustar o espaçamento superior. O ícone de lápis próprio do empreendimento continua disponível.

## Atualização da v0.2.2
1. Faça backup do seu repositório ou salve o commit atual.
2. Substitua `src/ui.py` pelo arquivo deste pacote.
3. Substitua `app.py` se também quiser atualizar a identificação da versão para `0.2.3`.
4. Faça commit no GitHub, espere a implantação do Streamlit e atualize a página com Ctrl + F5.
5. Confira se a barra com Share/estrela/GitHub desapareceu e se o cabeçalho/ícone lápis está visível.

**Sem SQL**: não é necessário atualizar o Supabase ou reenviar documentos.

Observação: o botão nativo de recolher/expandir a barra lateral pode ter posição diferente dependendo da versão do Streamlit; se ele for ocultado junto com a barra nativa, a barra lateral continuará aberta na inicialização.
