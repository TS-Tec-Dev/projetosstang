"""Edição cadastral do empreendimento (sem alterar vínculos, anexos ou tarefas)."""

from datetime import date, datetime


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


# Colunas editáveis em public.projects; não modificar ID, owner_id ou created_at.
PROJECT_EDITABLE_FIELDS = frozenset({
    'title', 'client_name', 'location', 'description', 'start_date', 'target_date'
})


def _date_iso(value, name: str, optional: bool = False):
    """Armazena datas em ISO (DATE do PostgreSQL); a interface exibe DD/MM/AAAA."""
    if optional and value is None:
        return None
    if isinstance(value, date) and not isinstance(value, datetime):
        return value.isoformat()
    if isinstance(value, str):
        try:
            return date.fromisoformat(value).isoformat()
        except ValueError:
            pass
    raise ValueError(f'Data inválida para {name}.')


def prepare_project_changes(*, title, client_name, location, description, start_date, target_date):
    """Valida formulário sem alterar dados relacionados ao empreendimento."""
    name = normalize_project_name(title)
    for field, value in (
        ('Cliente / empresa', client_name),
        ('Localização / endereço', location),
        ('Descrição do escopo', description),
    ):
        if not isinstance(value, str):
            raise ValueError(f'{field} deve ser preenchido com texto.')
    start = _date_iso(start_date, 'início')
    target = _date_iso(target_date, 'previsão de conclusão', optional=True)
    if target is not None and target < start:
        raise ValueError('A previsão de conclusão não pode ser anterior à data de início.')
    changes = {
        'title': name,
        'client_name': ' '.join(client_name.split()),
        'location': ' '.join(location.split()),
        'description': description.strip(),
        'start_date': start,
        'target_date': target,
    }
    assert set(changes) == PROJECT_EDITABLE_FIELDS
    return changes


def update_project_details(client, project_id: str, **data) -> dict:
    """Atualiza somente as seis colunas de identificação de um projeto.

    Usa a sessão Supabase do próprio usuário, sujeita à RLS. Não usa service_role.
    """
    if not project_id:
        raise ValueError('Nenhum empreendimento selecionado.')
    changes = prepare_project_changes(**data)
    result = client.table('projects').update(changes).eq('id', project_id).execute()
    records = result.data or []
    if not records or str(records[0].get('id')) != str(project_id):
        raise PermissionError('O Supabase não confirmou a edição. Verifique suas permissões.')
    updated = records[0]
    for field, value in changes.items():
        if updated.get(field) != value:
            raise RuntimeError('O Supabase retornou dados diferentes dos enviados: ' + field)
    return updated
