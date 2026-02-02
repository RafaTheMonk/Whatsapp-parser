# Guia Rapido de Tags - WhatsApp Parser

> **Criado por Rafael Brito** | [@RafaTheMonk](https://github.com/RafaTheMonk)

Cole este guia no seu WhatsApp para referencia rapida!
Use as tags no **INICIO** da mensagem.

---

## Credenciais e Seguranca
```
senha: sua_senha_aqui
token: sua_api_key_aqui
codigo: CUPOM20OFF
pin: 123456
```

## Links e Recursos
```
link: https://site.com
video: https://youtube.com/watch?v=xxx
artigo: https://medium.com/artigo
podcast: https://spotify.com/episode/xxx
tutorial: Como usar Docker
docs: https://docs.python.org
```

## Aprendizado
```
estudar: Docker e Kubernetes
curso: AWS Cloud Practitioner
livro: Clean Code - Uncle Bob
aula: Calculo 2 prova quinta
workshop: Python Brasil 2026
```

## Trabalho e Carreira
```
vaga: Dev Jr - linkedin.com/jobs/xxx
projeto: Ideia de app financeiro
tarefa: Entregar relatorio sexta
reuniao: Daily 9h com o time
deadline: Projeto X dia 15
meta: 100 commits este mes
feedback: Melhorar comunicacao
```

## Contatos
```
telefone: 11 99999-8888 (Joao)
email: contato@empresa.com
endereco: Rua X, 123 - SP
perfil: github.com/fulano
```

## Financas
```
pagar: Luz R$180 vence dia 15
receber: Freelance R$500
pix: chave@email.com
investimento: PETR4 boa entrada
orcamento: PC novo R$5000
```

## Pessoal
```
lembrete: Reuniao 15h amanha
comprar: Leite, pao, cafe
receita: Bolo de cenoura da vo
aniversario: Maria 15/03
presente: Fone bluetooth pro pai
rotina: Academia seg/qua/sex
```

## Entretenimento
```
assistir: Oppenheimer
musica: Bohemian Rhapsody - Queen
jogar: Baldur's Gate 3
ler: Artigo sobre IA
evento: Show Coldplay 20/03
```

## Saude
```
saude: Consulta dentista 10/02 14h
exercicio: Peito e triceps
dieta: Cortar acucar
mental: App Headspace
sono: Dormir antes das 23h
```

## Viagem
```
viagem: SP -> RJ 15/03 Latam
reserva: Hotel Centro R$200
passeio: Cristo Redentor
```

## Tecnologia
```
bug: Login quebrando no Safari
feature: Dark mode no app
config: DATABASE_URL=xxx
comando: docker-compose up -d
repo: github.com/user/projeto
```

## Outros
```
importante: Backup do servidor
ideia: App para idosos
citacao: "Done is better than perfect"
referencia: Artigo sobre clean code
```

---

## Formatos Aceitos

```
tag: conteudo         <- RECOMENDADO
#tag conteudo
[tag] conteudo
tag -> conteudo
```

---

## Deteccao Automatica (funciona sem tag)

- Links do YouTube -> detecta como `video`
- Links de vagas -> detecta como `vaga`
- Links GitHub/GitLab -> detecta como `repo`
- Outros links -> detecta como `link`
- Emails -> detecta como `email`
- Telefones -> detecta como `telefone`
- Chaves PIX -> detecta como `pix`
