# CronogramaObras Cloud v0.2.1 — Renomear empreendimento

## Novidade
Na aba **Cronograma**, abra **✏️ Alterar nome do empreendimento**, informe o novo nome e clique em **Salvar novo nome**.

- Altera somente `public.projects.title` no Supabase; mantém o mesmo ID e os vínculos existentes.
- Atualiza o cabeçalho do empreendimento e a caixa **Empreendimento ativo** para todos os usuários após recarregar a página.
- **Administrador** e **Padrão** podem renomear, de acordo com a política RLS já existente; **Visualizador** não pode alterar.
- Validação: de 3 a 180 caracteres, com espaços duplicados removidos.
- Nenhuma migração SQL é necessária para instalações que já usam o esquema e as permissões da v0.2.0.

## Instalação

1. Na aba **Backups**, faça uma cópia de segurança antes de atualizar.
2. No GitHub `TS-Tec-Dev/projetosstang`, atualize `app.py` e adicione `src/project_settings.py` a partir do pacote de atualização.
3. Aguarde o redeploy do Streamlit e reinicie o aplicativo se necessário. Atualize a tela com `Ctrl + F5`.
4. Confirme no menu lateral que aparece **Versão 0.2.1**.
5. Abra **Cronograma → Alterar nome do empreendimento**, edite o nome e clique em **Salvar novo nome**.
6. Verifique que o nome mudou no cabeçalho e na lista de empreendimentos, sem perder o cronograma.

**Atenção:** o código foi validado localmente, mas não foi implantado nem testado com seu banco Supabase nesta sessão. Não execute o SQL completo de versões antigas.
