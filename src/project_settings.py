"""Operações de identificação do empreendimento (sem alterar vínculos ou tarefas)."""


def normalize_project_name(name: str) -> str:
    """Normaliza espaçamento e valida o limite utilizado pelo banco Supabase."""
    if not isinstance(name, str):
        raise ValueError('Informe o nome do empreendimento.')
    title = ' '.join(name.split())
    if not (3 <= len(title) <= 180):
        raise ValueError('O nome do empreendimento deve ter entre 3 e 180 caracteres.')
    return title


def rename_project(client, project_id: str, title: str) -> dict:
    """Atualiza somente projects.title. A política RLS determina quem pode editar.

    Não muda o ID, o proprietário, datas, etapas, tarefas, arquivos ou finanças.
    """
    name = normalize_project_name(title)
    if not project_id:
        raise ValueError('Nenhum empreendimento selecionado.')
    result = client.table('projects').update({'title': name}).eq('id', project_id).execute()
    data = result.data or []
    if not data or data[0].get('id') != project_id or data[0].get('title') != name:
        raise PermissionError('O Supabase não confirmou a alteração. Verifique se sua conta tem permissão de edição.')
    return data[0]
