# Workflow Antigravity — snippet, não script de esteira

O arquivo `antigravity_workflow.py.txt` é um workflow para o runner do
Antigravity (`run_workflow`), não um script Python executável isolado.

Ele usa `args`, `log`, `phase` e `agent`, além de `await` no nível do módulo.
Esses nomes são fornecidos pelo runner do Antigravity; por isso o arquivo está
com extensão `.py.txt` e fora do `py_compile`/testes da esteira.

Para usar: carregue/cole o conteúdo no runner de workflow do Antigravity, com
`ep_id` e `title` no contexto. Não execute diretamente com
`python tools/antigravity_workflow.py`.