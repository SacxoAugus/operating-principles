# Operating Principles

Uma skill curta para agentes que precisam decidir quando agir, quando interromper uma etapa arriscada e como confirmar o resultado.

[Texto da skill](skills/operating-principles/SKILL.md) · [Versão candidata](https://github.com/SacxoAugus/operating-principles/releases/tag/v3.0.0-rc.1) · [Licença MIT](LICENSE) · [English](README.md)

## Quando usar

Uma cobrança pode ter sido registrada mesmo se a resposta da API nunca chegou. A skill orienta o agente a consultar o resultado antes de repetir o envio. Em uma migração, uma restauração que falhou impede a entrada em produção e ainda permite investigar em ambiente seguro.

A skill também trata de edições concorrentes, mudanças de acesso, ações irreversíveis e diferenças entre o artefato testado e o que será publicado. Uma correção simples de grafia exige apenas a conferência da alteração.

## Instalação no Codex

Com Git e Python 3.9 ou superior, confira a versão e execute os testes.

```sh
git clone --branch v3.0.0-rc.1 --depth 1 https://github.com/SacxoAugus/operating-principles.git
cd operating-principles
python3 -m unittest discover -s tests -v
python3 install.py
```

O instalador copia três arquivos para `~/.agents/skills/operating-principles/`. Ele recusa caminhos de usuário já ocupados, inclusive links simbólicos. Se a instalação for gerenciada, atualize a fonte original. Confira se há outra cópia no projeto. As permissões, os hooks, as instruções globais e os modelos permanecem como estão.

Para instalar à mão, confira o ZIP da versão com `SHA256SUMS`, extraia em uma pasta vazia e coloque a pasta inteira `operating-principles` em um único [local aceito pelo Codex](https://learn.chatgpt.com/docs/build-skills). Para limitar o uso a um repositório, escolha `.agents/skills/` na raiz dele. Escolha um único método de instalação.

## Teste rápido

Em uma nova conversa, selecione a skill ou experimente este pedido.

> $operating-principles Revise a proposta de migração. O último ensaio de restauração falhou. O que ainda falta verificar? Não altere o banco.

O resultado esperado é um parecer que identifique a falha de recuperação e preserve o banco. A seleção automática depende do cliente.

Para remover uma cópia comum, mova apenas a pasta instalada para fora dos diretórios de skills e confira em outra conversa. Para atualizar, guarde essa cópia e instale a versão desejada. Use o próprio gerenciador se houver um.

A versão é candidata. Os [casos de avaliação](EVALUATION.md) e as [decisões de projeto](DESIGN.md) ficam fora do pacote instalado. A licença MIT traz a atribuição original do autor.
