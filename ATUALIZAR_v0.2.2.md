# CronogramaObras Cloud v0.2.2 — Lápis no cabeçalho

A versão 0.2.2 move **Alterar nome do empreendimento** da aba **Cronograma** para um ícone de lápis (✎) ao lado do nome no cabeçalho, como solicitado.

- Administrador e usuário Padrão: visualizar lápis, abrir janela, salvar nome.
- Visualizador: vê o título, sem lápis.
- Atualiza apenas o campo `public.projects.title`, preservando ID, anexos, tarefas, KML, cronograma e valores.
- A caixa **Empreendimento ativo** e o cabeçalho serão atualizados após salvar.
- Sem necessidade de SQL novo (utiliza a mesma política RLS da v0.2.1).

## Atualização do seu sistema online

1. Faça um backup pela aba **Backups**.
2. No repositório GitHub `TS-Tec-Dev/projetosstang`, substitua somente `app.py` e `src/ui.py` do pacote de correção. Mantenha `src/project_settings.py` da versão v0.2.1.
3. Aguarde a publicação do Streamlit e reinicie o aplicativo se necessário.
4. Confirme no menu lateral **Versão 0.2.2**.
5. No cabeçalho, clique em ✎ ao lado do nome, altere e salve.

**Segurança:** somente usuários com perfil administrador ou padrão recebem o botão. O banco Supabase continua aplicando suas políticas RLS sobre a operação `UPDATE`. Não exponha chaves de administração no Streamlit.
