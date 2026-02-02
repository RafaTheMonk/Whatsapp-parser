# WhatsApp Self-Chat Parser

> **Criado por Rafael Brito** | [@RafaTheMonk](https://github.com/RafaTheMonk)

Sistema para organizar anotacoes feitas na conversa do WhatsApp consigo mesmo usando **tags padronizadas**.

## Como Funciona

1. **Voce anota no WhatsApp** usando tags simples
2. **Exporta a conversa** pelo proprio WhatsApp
3. **Roda o parser** e recebe tudo organizado em JSON, CSV ou Markdown

---

## Instalacao

```bash
# Clone o repositorio
git clone https://github.com/seu-usuario/whatsapp-parser.git
cd whatsapp-parser

# Nao precisa instalar dependencias - Python puro!
# Requer Python 3.8+
```

---

## Uso Rapido

```bash
# Uso basico (gera JSON)
python parser.py chat.txt

# Gerar CSV
python parser.py chat.txt --output csv

# Gerar Markdown
python parser.py chat.txt --output md

# Gerar todos os formatos
python parser.py chat.txt --output all

# Ver tags disponiveis
python parser.py --tags

# Desabilitar deteccao automatica
python parser.py chat.txt --no-auto-detect

# Especificar diretorio de saida
python parser.py chat.txt --output-dir ./output
```

---

## Tags Disponiveis

Use estas tags no **inicio** das suas mensagens:

### Credenciais e Seguranca
| Tag | Aliases | Exemplo |
|-----|---------|---------|
| `senha:` | pass, password, pwd, login | `senha: netflix abc123` |
| `token:` | apikey, api_key, key, secret | `token: sk-xxxxxxxxxxxx` |
| `codigo:` | code, cupom, voucher, promo | `codigo: DESCONTO20` |
| `pin:` | otp, 2fa, verificacao | `pin: 123456` |

### Links e Recursos
| Tag | Aliases | Exemplo |
|-----|---------|---------|
| `link:` | url, site, website | `link: https://docs.python.org` |
| `video:` | yt, youtube, vimeo | `video: https://youtube.com/watch?v=xxx` |
| `artigo:` | article, post, blog | `artigo: https://medium.com/xxx` |
| `podcast:` | pod, audio, episodio | `podcast: https://spotify.com/episode/xxx` |
| `tutorial:` | howto, guia, guide | `tutorial: Como usar Docker` |
| `documentacao:` | docs, doc, ref | `docs: https://docs.python.org` |

### Aprendizado
| Tag | Aliases | Exemplo |
|-----|---------|---------|
| `estudar:` | study, aprender, learn | `estudar: Docker e Kubernetes` |
| `curso:` | course, certificacao, bootcamp | `curso: AWS Cloud Practitioner` |
| `livro:` | book, leitura, ebook | `livro: Clean Code - Uncle Bob` |
| `aula:` | class, materia, prova | `aula: Calculo 2 prova quinta` |
| `workshop:` | evento, meetup, webinar | `workshop: Python Brasil 2026` |

### Trabalho e Carreira
| Tag | Aliases | Exemplo |
|-----|---------|---------|
| `vaga:` | job, emprego, freela | `vaga: Dev Jr na XYZ` |
| `projeto:` | project, ideia, mvp | `projeto: App de controle financeiro` |
| `tarefa:` | task, todo, fazer | `tarefa: Enviar relatorio ate sexta` |
| `reuniao:` | meeting, call, daily | `reuniao: Daily 9h` |
| `deadline:` | prazo, entrega, vencimento | `deadline: Projeto X dia 15` |
| `meta:` | goal, objetivo, okr | `meta: 100 commits este mes` |
| `feedback:` | review, avaliacao | `feedback: Melhorar comunicacao` |

### Contatos
| Tag | Aliases | Exemplo |
|-----|---------|---------|
| `telefone:` | tel, phone, celular | `telefone: 11 99999-8888 (Joao)` |
| `email:` | mail, e-mail | `email: contato@empresa.com` |
| `endereco:` | address, local, cep | `endereco: Rua X, 123 - SP` |
| `perfil:` | profile, instagram, linkedin | `perfil: github.com/fulano` |

### Financas
| Tag | Aliases | Exemplo |
|-----|---------|---------|
| `pagar:` | pay, conta, boleto | `pagar: Luz R$180 dia 15` |
| `receber:` | receive, entrada, salario | `receber: Freelance R$500` |
| `pix:` | chave_pix, transferencia | `pix: email@teste.com` |
| `investimento:` | invest, acao, cripto | `investimento: PETR4 boa entrada` |
| `orcamento:` | budget, cotacao, preco | `orcamento: PC novo R$5000` |

### Pessoal
| Tag | Aliases | Exemplo |
|-----|---------|---------|
| `lembrete:` | reminder, nota, memo | `lembrete: Reuniao 15h amanha` |
| `comprar:` | buy, shopping, lista | `comprar: Leite, pao, cafe` |
| `receita:` | recipe, comida, food | `receita: Bolo de cenoura da vo` |
| `aniversario:` | birthday, niver | `aniversario: Maria 15/03` |
| `presente:` | gift, regalo | `presente: Fone bluetooth pro pai` |
| `rotina:` | routine, habito | `rotina: Academia seg/qua/sex` |

### Entretenimento
| Tag | Aliases | Exemplo |
|-----|---------|---------|
| `assistir:` | watch, filme, serie | `assistir: Oppenheimer` |
| `musica:` | music, song, playlist | `musica: Bohemian Rhapsody` |
| `jogar:` | game, jogo, play | `jogar: Baldur's Gate 3` |
| `ler:` | read, leitura | `ler: Artigo sobre IA` |
| `evento:` | show, teatro, cinema | `evento: Show Coldplay 20/03` |

### Saude
| Tag | Aliases | Exemplo |
|-----|---------|---------|
| `saude:` | health, medico, consulta | `saude: Dentista 10/02 14h` |
| `exercicio:` | treino, gym, workout | `exercicio: Peito e triceps` |
| `dieta:` | diet, alimentacao | `dieta: Cortar acucar` |
| `mental:` | terapia, meditacao | `mental: App Headspace` |
| `sono:` | sleep, dormir | `sono: Dormir antes das 23h` |

### Viagem
| Tag | Aliases | Exemplo |
|-----|---------|---------|
| `viagem:` | travel, trip, voo | `viagem: SP -> RJ 15/03` |
| `reserva:` | booking, airbnb, hotel | `reserva: Hotel Centro R$200` |
| `passeio:` | tour, turistico | `passeio: Cristo Redentor` |

### Tecnologia
| Tag | Aliases | Exemplo |
|-----|---------|---------|
| `bug:` | erro, fix, issue | `bug: Login quebrando no Safari` |
| `feature:` | funcionalidade, melhoria | `feature: Dark mode no app` |
| `config:` | setup, settings, env | `config: DATABASE_URL=xxx` |
| `comando:` | cmd, terminal, cli | `comando: docker-compose up -d` |
| `repo:` | repositorio, github, git | `repo: github.com/user/projeto` |

### Outros
| Tag | Aliases | Exemplo |
|-----|---------|---------|
| `importante:` | urgent, prioridade | `importante: Backup do servidor` |
| `ideia:` | insight, pensamento | `ideia: App para idosos` |
| `citacao:` | quote, frase | `citacao: "Done is better than perfect"` |
| `referencia:` | ref, bookmark, favorito | `referencia: Artigo sobre clean code` |

---

## Formatos de Tag Aceitos

O parser reconhece **4 formatos** de tag:

```
tag: conteudo          # Formato padrao (recomendado)
#tag conteudo          # Estilo hashtag
[tag] conteudo         # Estilo colchetes
tag -> conteudo        # Estilo seta
```

**Exemplos equivalentes:**
```
senha: minhasenha123
#senha minhasenha123
[senha] minhasenha123
senha -> minhasenha123
```

---

## Deteccao Automatica

Mesmo **sem tags**, o parser detecta automaticamente:

| Conteudo | Detectado como |
|----------|----------------|
| URLs do YouTube | `video` |
| URLs de vagas (Gupy, LinkedIn Jobs, Indeed, etc.) | `vaga` |
| URLs do GitHub/GitLab | `repo` |
| URLs de podcasts (Spotify, Apple) | `podcast` |
| Outras URLs | `link` |
| Emails | `email` |
| Telefones (BR e internacionais) | `telefone` |
| Chaves PIX / QR Code PIX | `pix` |

---

## Como Exportar do WhatsApp

**No celular:**
1. Abra a conversa consigo mesmo
2. Menu (3 pontos) > **Mais** > **Exportar conversa**
3. Escolha **Sem midia**
4. Salve o arquivo `.txt`

---

## Estrutura do JSON de Saida

```json
{
  "metadata": {
    "generated_at": "2026-02-02T10:30:00",
    "total_items": 150,
    "total_untagged": 45,
    "stats": {
      "link": 30,
      "estudar": 25,
      "senha": 10
    }
  },
  "items": {
    "senha": [
      {
        "content": "netflix abc123",
        "date": "2025-10-15T14:30:00",
        "metadata": {}
      }
    ],
    "link": [
      {
        "content": "https://github.com/xxx",
        "date": "2025-10-16T09:00:00",
        "metadata": {"url": "https://github.com/xxx"}
      }
    ]
  },
  "untagged": [
    {
      "date": "2025-10-17T12:00:00",
      "content": "mensagem sem tag"
    }
  ]
}
```

---

## Personalizacao

### Adicionar novas tags

Edite o dicionario `TAGS_CONFIG` no `parser.py`:

```python
TAGS_CONFIG = {
    # ... tags existentes ...

    # Sua nova tag
    "academia": {
        "emoji": "💪",
        "description": "Treinos e exercicios",
        "aliases": ["treino", "gym", "workout"]
    },
}
```

---

## Dicas de Uso

1. **Uma informacao por mensagem** - Facilita organizacao
2. **Use a tag no inicio** - Parser reconhece melhor
3. **Seja consistente** - Use sempre as mesmas tags
4. **Adicione contexto** - `telefone: 99999-8888 (Joao do RH)`

### Exemplos do dia a dia

```
# Manha - anotando coisas rapidas
senha: wifi escritorio -> Empresa@2025
estudar: Kubernetes basico essa semana
vaga: https://linkedin.com/jobs/xxx - Dev Python
tarefa: Entregar relatorio ate sexta 17h

# Tarde - mais anotacoes
link: https://artigo-interessante.com
telefone: 11 98888-7777 (Suporte TI)
pagar: Internet R$99 vence dia 10

# Noite - entretenimento
assistir: The Bear temporada 3
musica: playlist foco spotify.com/xxx
```

---

## Requisitos

- Python 3.8+
- Sem dependencias externas

---

## Licenca

MIT License - Use como quiser!

---

## Contribuicoes

PRs sao bem-vindos! Veja [CONTRIBUTING.md](CONTRIBUTING.md) para detalhes.

Ideias para melhorar:

- [ ] Suporte a mais idiomas
- [ ] Deteccao de datas em lembretes
- [ ] Integracao com Google Calendar
- [ ] API REST para uso como servico
- [ ] Interface web para upload

---

## Autor

**Rafael Brito** - [@RafaTheMonk](https://github.com/RafaTheMonk)

---

*Se este projeto te ajudou, deixe uma ⭐ no repositorio!*
