# CronogramaObras Cloud v0.2.4 — Edição completa pelo lápis do cabeçalho

A edição antes restrita ao nome agora permite alterar **os seis dados cadastráveis do empreendimento** diretamente pelo ícone de lápis junto ao título:

- Nome do empreendimento;
- Cliente / empresa;
- Município / endereço de referência;
- Data de início;
- Previsão de conclusão (opcional);
- Descrição do escopo.

As datas são exibidas em **DD/MM/AAAA** nos controles e convertidas para ISO (`AAAA-MM-DD`) na API/PostgreSQL. A validação não permite previsão anterior à data de início. Para empreendimentos sem data de previsão, marque **Sem previsão de conclusão definida**.

O salvamento atualiza somente `public.projects` no mesmo `id`; não modifica tarefas, arquivos KML, documentos, orçamento ou cronograma. O projeto continuará selecionado no menu **Empreendimento ativo**. A atualização utiliza a autenticação do usuário e as políticas RLS atuais: **Administrador** e **Padrão** podem editar, **Visualizador** apenas consulta.

## Instalação para quem já tem v0.2.3

1. Faça backup dos dados do sistema e do repositório atual.
2. Na raiz do repositório `TS-Tec-Dev/projetosstang`, substitua `app.py` e `src/project_settings.py` pelos arquivos deste pacote de atualização, preservando os outros arquivos.
3. Confirme o commit e atualize/reinicie a aplicação no Streamlit. Atualize a página com **Ctrl + F5**.
4. Verifique **Versão 0.2.4** na barra lateral. Selecione um empreendimento e clique no **✎** ao lado do título.
5. Atualize os dados e clique em **Salvar alterações**. Verifique o cabeçalho e o seletor.

**Não execute SQL novo** para essa mudança. A tabela `public.projects` já contém as colunas utilizadas, e a política RLS de atualização existe na versão anterior. Não execute novamente os SQLs de instalação completa. A aplicação e a migração não foram implantadas nem validadas diretamente no seu ambiente Supabase/Streamlit.
