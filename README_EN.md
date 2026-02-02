# WhatsApp Self-Chat Parser

> Created by **Rafael Brito** | [GitHub](https://github.com/RafaTheMonk)

A system to organize notes made in WhatsApp self-conversations using **standardized tags**.

## How It Works

1. **You take notes on WhatsApp** using simple tags
2. **Export the conversation** through WhatsApp itself
3. **Run the parser** and get everything organized in JSON, CSV, or Markdown

---

## Installation

```bash
# Clone the repository
git clone https://github.com/RafaTheMonk/Whatsapp-parser.git
cd Whatsapp-parser

# No dependencies needed - Pure Python!
# Requires Python 3.8+
```

---

## Quick Start

```bash
# Basic usage (generates JSON)
python parser.py chat.txt

# Generate CSV
python parser.py chat.txt --output csv

# Generate Markdown
python parser.py chat.txt --output md

# Generate all formats
python parser.py chat.txt --output all

# Show available tags
python parser.py --tags

# Disable auto-detection
python parser.py chat.txt --no-auto-detect

# Specify output directory
python parser.py chat.txt --output-dir ./output
```

---

## Available Tags

Use these tags at the **beginning** of your messages:

### Credentials & Security
| Tag | Aliases | Example |
|-----|---------|---------|
| `senha:` | pass, password, pwd, login | `senha: netflix abc123` |
| `token:` | apikey, api_key, key, secret | `token: sk-xxxxxxxxxxxx` |
| `codigo:` | code, coupon, voucher, promo | `codigo: DISCOUNT20` |
| `pin:` | otp, 2fa, verification | `pin: 123456` |

### Links & Resources
| Tag | Aliases | Example |
|-----|---------|---------|
| `link:` | url, site, website | `link: https://docs.python.org` |
| `video:` | yt, youtube, vimeo | `video: https://youtube.com/watch?v=xxx` |
| `artigo:` | article, post, blog | `artigo: https://medium.com/xxx` |
| `podcast:` | pod, audio, episode | `podcast: https://spotify.com/episode/xxx` |
| `tutorial:` | howto, guide | `tutorial: How to use Docker` |
| `documentacao:` | docs, doc, ref | `docs: https://docs.python.org` |

### Learning
| Tag | Aliases | Example |
|-----|---------|---------|
| `estudar:` | study, learn | `estudar: Docker and Kubernetes` |
| `curso:` | course, certification, bootcamp | `curso: AWS Cloud Practitioner` |
| `livro:` | book, reading, ebook | `livro: Clean Code - Uncle Bob` |
| `aula:` | class, subject, exam | `aula: Calculus 2 exam Thursday` |
| `workshop:` | event, meetup, webinar | `workshop: Python Brasil 2026` |

### Work & Career
| Tag | Aliases | Example |
|-----|---------|---------|
| `vaga:` | job, employment, freelance | `vaga: Jr Dev at XYZ` |
| `projeto:` | project, idea, mvp | `projeto: Financial control app` |
| `tarefa:` | task, todo | `tarefa: Send report by Friday` |
| `reuniao:` | meeting, call, daily | `reuniao: Daily 9am` |
| `deadline:` | due, delivery | `deadline: Project X on the 15th` |
| `meta:` | goal, objective, okr | `meta: 100 commits this month` |
| `feedback:` | review, evaluation | `feedback: Improve communication` |

### Contacts
| Tag | Aliases | Example |
|-----|---------|---------|
| `telefone:` | tel, phone, cell | `telefone: 11 99999-8888 (John)` |
| `email:` | mail, e-mail | `email: contact@company.com` |
| `endereco:` | address, location, zip | `endereco: 123 Main St` |
| `perfil:` | profile, instagram, linkedin | `perfil: github.com/user` |

### Finances
| Tag | Aliases | Example |
|-----|---------|---------|
| `pagar:` | pay, bill, invoice | `pagar: Electric $180 due 15th` |
| `receber:` | receive, income, salary | `receber: Freelance $500` |
| `pix:` | pix_key, transfer | `pix: key@email.com` |
| `investimento:` | invest, stock, crypto | `investimento: AAPL good entry` |
| `orcamento:` | budget, quote, price | `orcamento: New PC $5000` |

### Personal
| Tag | Aliases | Example |
|-----|---------|---------|
| `lembrete:` | reminder, note, memo | `lembrete: Meeting 3pm tomorrow` |
| `comprar:` | buy, shopping, list | `comprar: Milk, bread, coffee` |
| `receita:` | recipe, food | `receita: Grandma's carrot cake` |
| `aniversario:` | birthday | `aniversario: Mary 03/15` |
| `presente:` | gift | `presente: Bluetooth headphones for dad` |
| `rotina:` | routine, habit | `rotina: Gym Mon/Wed/Fri` |

### Entertainment
| Tag | Aliases | Example |
|-----|---------|---------|
| `assistir:` | watch, movie, series | `assistir: Oppenheimer` |
| `musica:` | music, song, playlist | `musica: Bohemian Rhapsody` |
| `jogar:` | game, play | `jogar: Baldur's Gate 3` |
| `ler:` | read, reading | `ler: Article about AI` |
| `evento:` | show, theater, cinema | `evento: Coldplay show 03/20` |

### Health
| Tag | Aliases | Example |
|-----|---------|---------|
| `saude:` | health, doctor, appointment | `saude: Dentist 02/10 2pm` |
| `exercicio:` | workout, gym, training | `exercicio: Chest and triceps` |
| `dieta:` | diet, nutrition | `dieta: Cut sugar` |
| `mental:` | therapy, meditation | `mental: Headspace app` |
| `sono:` | sleep | `sono: Sleep before 11pm` |

### Travel
| Tag | Aliases | Example |
|-----|---------|---------|
| `viagem:` | travel, trip, flight | `viagem: NYC -> LA 03/15` |
| `reserva:` | booking, airbnb, hotel | `reserva: Downtown Hotel $200` |
| `passeio:` | tour, sightseeing | `passeio: Statue of Liberty` |

### Technology
| Tag | Aliases | Example |
|-----|---------|---------|
| `bug:` | error, fix, issue | `bug: Login breaking on Safari` |
| `feature:` | functionality, enhancement | `feature: Dark mode in app` |
| `config:` | setup, settings, env | `config: DATABASE_URL=xxx` |
| `comando:` | cmd, terminal, cli | `comando: docker-compose up -d` |
| `repo:` | repository, github, git | `repo: github.com/user/project` |

### Others
| Tag | Aliases | Example |
|-----|---------|---------|
| `importante:` | important, urgent, priority | `importante: Server backup` |
| `ideia:` | idea, insight, thought | `ideia: App for elderly` |
| `citacao:` | quote, phrase | `citacao: "Done is better than perfect"` |
| `referencia:` | ref, bookmark, favorite | `referencia: Clean code article` |

---

## Accepted Tag Formats

The parser recognizes **4 tag formats**:

```
tag: content          # Standard format (recommended)
#tag content          # Hashtag style
[tag] content         # Bracket style
tag -> content        # Arrow style
```

**Equivalent examples:**
```
senha: mypassword123
#senha mypassword123
[senha] mypassword123
senha -> mypassword123
```

---

## Auto-Detection

Even **without tags**, the parser automatically detects:

| Content | Detected as |
|---------|-------------|
| YouTube URLs | `video` |
| Job URLs (Gupy, LinkedIn Jobs, Indeed, etc.) | `vaga` |
| GitHub/GitLab URLs | `repo` |
| Podcast URLs (Spotify, Apple) | `podcast` |
| Other URLs | `link` |
| Emails | `email` |
| Phone numbers (BR and international) | `telefone` |
| PIX keys / PIX QR Code | `pix` |

---

## How to Export from WhatsApp

**On mobile:**
1. Open the conversation with yourself
2. Menu (3 dots) > **More** > **Export chat**
3. Choose **Without media**
4. Save the `.txt` file

---

## JSON Output Structure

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
      "content": "message without tag"
    }
  ]
}
```

---

## Customization

### Adding new tags

Edit the `TAGS_CONFIG` dictionary in `parser.py`:

```python
TAGS_CONFIG = {
    # ... existing tags ...

    # Your new tag
    "gym": {
        "emoji": "💪",
        "description": "Workouts and exercises",
        "aliases": ["workout", "training", "exercise"]
    },
}
```

---

## Usage Tips

1. **One piece of information per message** - Makes organization easier
2. **Use the tag at the beginning** - Parser recognizes better
3. **Be consistent** - Always use the same tags
4. **Add context** - `telefone: 99999-8888 (John from HR)`

### Daily examples

```
# Morning - quick notes
senha: office wifi -> Company@2025
estudar: Kubernetes basics this week
vaga: https://linkedin.com/jobs/xxx - Python Dev
tarefa: Submit report by Friday 5pm

# Afternoon - more notes
link: https://interesting-article.com
telefone: 11 98888-7777 (IT Support)
pagar: Internet $99 due on the 10th

# Evening - entertainment
assistir: The Bear season 3
musica: focus playlist spotify.com/xxx
```

---

## Requirements

- Python 3.8+
- No external dependencies

---

## License

MIT License - Use as you wish!

---

## Author

**Rafael Brito** - [@RafaTheMonk](https://github.com/RafaTheMonk)

---

## Contributing

PRs are welcome! Ideas for improvement:

- [ ] Support for more languages
- [ ] Date detection in reminders
- [ ] Google Calendar integration
- [ ] REST API for service usage
- [ ] Web interface for upload
