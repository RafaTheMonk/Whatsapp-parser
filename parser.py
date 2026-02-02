#!/usr/bin/env python3
"""
WhatsApp Self-Chat Parser
Analisa conversas do WhatsApp consigo mesmo usando tags padronizadas.

Author: Rafael Brito (@RafaTheMonk)
GitHub: https://github.com/RafaTheMonk/Whatsapp-parser
License: MIT
Version: 1.0.0

Uso:
    python parser.py <arquivo_chat.txt> [--output json|csv|md] [--lang pt|en]
"""
# -*- coding: utf-8 -*- | rb:v1.0:2026 | 52616661656c20427269746f

import re
import json
import csv
import argparse
from datetime import datetime
from pathlib import Path
from dataclasses import dataclass, field, asdict
from typing import Optional
from collections import defaultdict


# ============================================================
# CONFIGURACAO DE TAGS - Personalize aqui!
# ============================================================

TAGS_CONFIG = {
    # Formato: "tag": {"emoji": "...", "description": "...", "aliases": [...]}

    # ═══════════════════════════════════════════════════════════
    # CREDENCIAIS E SEGURANCA
    # ═══════════════════════════════════════════════════════════
    "senha": {
        "emoji": "🔐",
        "description": "Senhas e credenciais",
        "aliases": ["pass", "password", "pwd", "login", "acesso"]
    },
    "token": {
        "emoji": "🎫",
        "description": "Tokens e API keys",
        "aliases": ["apikey", "api_key", "key", "secret", "bearer"]
    },
    "codigo": {
        "emoji": "🔢",
        "description": "Codigos diversos",
        "aliases": ["code", "cod", "cupom", "voucher", "desconto", "promo"]
    },
    "pin": {
        "emoji": "🔑",
        "description": "PINs e codigos de acesso",
        "aliases": ["otp", "2fa", "verificacao"]
    },

    # ═══════════════════════════════════════════════════════════
    # LINKS E RECURSOS
    # ═══════════════════════════════════════════════════════════
    "link": {
        "emoji": "🔗",
        "description": "Links uteis",
        "aliases": ["url", "site", "website", "www", "pagina"]
    },
    "video": {
        "emoji": "🎬",
        "description": "Videos para assistir",
        "aliases": ["yt", "youtube", "vimeo", "tiktok", "reels"]
    },
    "artigo": {
        "emoji": "📰",
        "description": "Artigos para ler",
        "aliases": ["article", "post", "blog", "noticia", "news"]
    },
    "podcast": {
        "emoji": "🎙️",
        "description": "Podcasts para ouvir",
        "aliases": ["pod", "audio", "episodio"]
    },
    "tutorial": {
        "emoji": "📖",
        "description": "Tutoriais e guias",
        "aliases": ["howto", "guia", "guide", "manual"]
    },
    "documentacao": {
        "emoji": "📚",
        "description": "Documentacao tecnica",
        "aliases": ["docs", "doc", "ref", "referencia", "api"]
    },

    # ═══════════════════════════════════════════════════════════
    # APRENDIZADO E EDUCACAO
    # ═══════════════════════════════════════════════════════════
    "estudar": {
        "emoji": "📚",
        "description": "Conteudos para estudar",
        "aliases": ["study", "aprender", "learn", "revisar"]
    },
    "curso": {
        "emoji": "🎓",
        "description": "Cursos e certificacoes",
        "aliases": ["course", "certificacao", "cert", "treinamento", "bootcamp"]
    },
    "livro": {
        "emoji": "📖",
        "description": "Livros para ler",
        "aliases": ["book", "leitura", "ebook", "kindle"]
    },
    "aula": {
        "emoji": "🏫",
        "description": "Aulas e materias",
        "aliases": ["class", "materia", "disciplina", "prova"]
    },
    "workshop": {
        "emoji": "🛠️",
        "description": "Workshops e eventos",
        "aliases": ["evento", "meetup", "conferencia", "webinar"]
    },

    # ═══════════════════════════════════════════════════════════
    # TRABALHO E CARREIRA
    # ═══════════════════════════════════════════════════════════
    "vaga": {
        "emoji": "💼",
        "description": "Vagas de emprego",
        "aliases": ["job", "emprego", "oportunidade", "trabalho", "freela"]
    },
    "projeto": {
        "emoji": "🚀",
        "description": "Ideias de projetos",
        "aliases": ["project", "ideia", "idea", "startup", "mvp"]
    },
    "tarefa": {
        "emoji": "✅",
        "description": "Tarefas pendentes",
        "aliases": ["task", "todo", "fazer", "pendencia", "acao"]
    },
    "reuniao": {
        "emoji": "👥",
        "description": "Reunioes agendadas",
        "aliases": ["meeting", "call", "meet", "daily", "standup"]
    },
    "deadline": {
        "emoji": "⏰",
        "description": "Prazos importantes",
        "aliases": ["prazo", "entrega", "vencimento", "limite"]
    },
    "meta": {
        "emoji": "🎯",
        "description": "Metas e objetivos",
        "aliases": ["goal", "objetivo", "okr", "kpi"]
    },
    "feedback": {
        "emoji": "💬",
        "description": "Feedbacks recebidos",
        "aliases": ["review", "avaliacao", "comentario"]
    },

    # ═══════════════════════════════════════════════════════════
    # CONTATOS
    # ═══════════════════════════════════════════════════════════
    "telefone": {
        "emoji": "📞",
        "description": "Numeros de telefone",
        "aliases": ["tel", "phone", "contato", "fone", "celular", "whatsapp"]
    },
    "email": {
        "emoji": "📧",
        "description": "Enderecos de e-mail",
        "aliases": ["mail", "e-mail", "correio"]
    },
    "endereco": {
        "emoji": "📍",
        "description": "Enderecos fisicos",
        "aliases": ["address", "local", "localizacao", "cep"]
    },
    "perfil": {
        "emoji": "👤",
        "description": "Perfis de redes sociais",
        "aliases": ["profile", "instagram", "linkedin", "github", "twitter", "x"]
    },

    # ═══════════════════════════════════════════════════════════
    # FINANCAS
    # ═══════════════════════════════════════════════════════════
    "pagar": {
        "emoji": "💰",
        "description": "Contas a pagar",
        "aliases": ["pay", "conta", "boleto", "fatura", "despesa"]
    },
    "receber": {
        "emoji": "💵",
        "description": "Valores a receber",
        "aliases": ["receive", "entrada", "salario", "pagamento"]
    },
    "pix": {
        "emoji": "💸",
        "description": "Chaves PIX",
        "aliases": ["chave_pix", "chavepix", "transferencia"]
    },
    "investimento": {
        "emoji": "📈",
        "description": "Investimentos e acoes",
        "aliases": ["invest", "acao", "fundo", "cripto", "bitcoin", "renda"]
    },
    "orcamento": {
        "emoji": "📊",
        "description": "Orcamentos e cotacoes",
        "aliases": ["budget", "cotacao", "preco", "valor"]
    },

    # ═══════════════════════════════════════════════════════════
    # PESSOAL E LEMBRETES
    # ═══════════════════════════════════════════════════════════
    "lembrete": {
        "emoji": "📝",
        "description": "Lembretes gerais",
        "aliases": ["reminder", "nota", "note", "memo", "anotacao"]
    },
    "comprar": {
        "emoji": "🛒",
        "description": "Lista de compras",
        "aliases": ["buy", "shopping", "lista", "mercado", "supermercado"]
    },
    "receita": {
        "emoji": "🍳",
        "description": "Receitas culinarias",
        "aliases": ["recipe", "comida", "food", "culinaria", "cozinha"]
    },
    "aniversario": {
        "emoji": "🎂",
        "description": "Aniversarios",
        "aliases": ["birthday", "niver", "data"]
    },
    "presente": {
        "emoji": "🎁",
        "description": "Ideias de presentes",
        "aliases": ["gift", "regalo", "lembranca"]
    },
    "rotina": {
        "emoji": "📅",
        "description": "Rotinas e habitos",
        "aliases": ["routine", "habito", "diario", "semanal"]
    },

    # ═══════════════════════════════════════════════════════════
    # ENTRETENIMENTO
    # ═══════════════════════════════════════════════════════════
    "assistir": {
        "emoji": "🎥",
        "description": "Filmes/series para assistir",
        "aliases": ["watch", "filme", "serie", "movie", "show", "netflix", "prime"]
    },
    "musica": {
        "emoji": "🎵",
        "description": "Musicas e playlists",
        "aliases": ["music", "song", "playlist", "spotify", "album", "artista"]
    },
    "jogar": {
        "emoji": "🎮",
        "description": "Jogos",
        "aliases": ["game", "jogo", "play", "steam", "playstation", "xbox"]
    },
    "ler": {
        "emoji": "📚",
        "description": "Conteudo para ler (geral)",
        "aliases": ["read", "leitura", "texto", "historia"]
    },
    "evento": {
        "emoji": "🎪",
        "description": "Eventos e shows",
        "aliases": ["show", "concerto", "teatro", "cinema", "exposicao"]
    },

    # ═══════════════════════════════════════════════════════════
    # SAUDE E BEM-ESTAR
    # ═══════════════════════════════════════════════════════════
    "saude": {
        "emoji": "💊",
        "description": "Lembretes de saude",
        "aliases": ["health", "medico", "remedio", "consulta", "exame"]
    },
    "exercicio": {
        "emoji": "💪",
        "description": "Exercicios e treinos",
        "aliases": ["treino", "gym", "workout", "academia", "corrida"]
    },
    "dieta": {
        "emoji": "🥗",
        "description": "Dieta e alimentacao",
        "aliases": ["diet", "alimentacao", "nutricao", "calorias"]
    },
    "mental": {
        "emoji": "🧠",
        "description": "Saude mental",
        "aliases": ["terapia", "meditacao", "ansiedade", "psico"]
    },
    "sono": {
        "emoji": "😴",
        "description": "Qualidade do sono",
        "aliases": ["sleep", "dormir", "insonia", "descanso"]
    },

    # ═══════════════════════════════════════════════════════════
    # VIAGEM
    # ═══════════════════════════════════════════════════════════
    "viagem": {
        "emoji": "✈️",
        "description": "Planejamento de viagens",
        "aliases": ["travel", "trip", "voo", "hotel", "passagem", "ferias"]
    },
    "reserva": {
        "emoji": "🏨",
        "description": "Reservas e hospedagem",
        "aliases": ["booking", "airbnb", "hospedagem", "quarto"]
    },
    "passeio": {
        "emoji": "🗺️",
        "description": "Passeios e pontos turisticos",
        "aliases": ["tour", "turistico", "visitar", "conhecer"]
    },

    # ═══════════════════════════════════════════════════════════
    # TECNOLOGIA E DEV
    # ═══════════════════════════════════════════════════════════
    "bug": {
        "emoji": "🐛",
        "description": "Bugs para corrigir",
        "aliases": ["erro", "fix", "issue", "problema"]
    },
    "feature": {
        "emoji": "✨",
        "description": "Features para implementar",
        "aliases": ["funcionalidade", "melhoria", "enhancement"]
    },
    "config": {
        "emoji": "⚙️",
        "description": "Configuracoes",
        "aliases": ["setup", "settings", "env", "ambiente"]
    },
    "comando": {
        "emoji": "💻",
        "description": "Comandos uteis",
        "aliases": ["cmd", "terminal", "cli", "script", "bash"]
    },
    "repo": {
        "emoji": "📦",
        "description": "Repositorios",
        "aliases": ["repositorio", "github", "gitlab", "git"]
    },

    # ═══════════════════════════════════════════════════════════
    # OUTROS
    # ═══════════════════════════════════════════════════════════
    "importante": {
        "emoji": "⭐",
        "description": "Itens importantes",
        "aliases": ["important", "urgente", "prioridade", "atencao"]
    },
    "ideia": {
        "emoji": "💡",
        "description": "Ideias gerais",
        "aliases": ["insight", "pensamento", "reflexao"]
    },
    "citacao": {
        "emoji": "💭",
        "description": "Citacoes e frases",
        "aliases": ["quote", "frase", "pensamento"]
    },
    "referencia": {
        "emoji": "🔖",
        "description": "Referencias para depois",
        "aliases": ["ref", "bookmark", "salvar", "favorito"]
    },
}

# Construir mapa de aliases para tags principais
ALIAS_MAP = {}
for tag, config in TAGS_CONFIG.items():
    ALIAS_MAP[tag.lower()] = tag
    for alias in config.get("aliases", []):
        ALIAS_MAP[alias.lower()] = tag


# ============================================================
# ESTRUTURAS DE DADOS
# ============================================================

@dataclass
class ParsedItem:
    """Item parseado de uma mensagem"""
    tag: str
    content: str
    raw_message: str
    date: datetime
    emoji: str = ""
    description: str = ""
    metadata: dict = field(default_factory=dict)

    def __post_init__(self):
        if self.tag in TAGS_CONFIG:
            self.emoji = TAGS_CONFIG[self.tag]["emoji"]
            self.description = TAGS_CONFIG[self.tag]["description"]


@dataclass
class ParseResult:
    """Resultado completo do parsing"""
    items: list
    stats: dict
    untagged: list
    errors: list


# ============================================================
# PARSER PRINCIPAL
# ============================================================

class WhatsAppParser:
    """Parser de mensagens do WhatsApp com tags"""

    # Padroes de data/hora do WhatsApp (BR e EN)
    DATE_PATTERNS = [
        # BR: 28/02/2025 06:20
        r"(\d{2}/\d{2}/\d{4} \d{2}:\d{2})",
        # EN: 2/28/25, 6:20 AM
        r"(\d{1,2}/\d{1,2}/\d{2,4},? \d{1,2}:\d{2}(?:\s?[AP]M)?)",
        # ISO: 2025-02-28 06:20
        r"(\d{4}-\d{2}-\d{2} \d{2}:\d{2})",
    ]

    # Padrao para identificar linha de mensagem
    MESSAGE_PATTERN = r"^(\d{1,2}[/\-]\d{1,2}[/\-]\d{2,4}[,\s]+\d{1,2}:\d{2}(?::\d{2})?(?:\s?[AP]M)?)\s*[-–]\s*([^:]+):\s*(.*)$"

    # Padrao para tags: tag: conteudo ou #tag conteudo
    TAG_PATTERNS = [
        r"^(\w+):\s*(.+)$",           # senha: minhasenha123
        r"^#(\w+)\s+(.+)$",           # #senha minhasenha123
        r"^\[(\w+)\]\s*(.+)$",        # [senha] minhasenha123
        r"^(\w+)\s*->\s*(.+)$",       # senha -> minhasenha123
    ]

    def __init__(self, detect_auto=True):
        self.detect_auto = detect_auto
        self.items = []
        self.untagged = []
        self.errors = []
        self.stats = defaultdict(int)

    def parse_date(self, date_str: str) -> Optional[datetime]:
        """Tenta parsear a data em varios formatos"""
        formats = [
            "%d/%m/%Y %H:%M",      # BR
            "%d/%m/%Y, %H:%M",     # BR com virgula
            "%m/%d/%Y %H:%M",      # US
            "%m/%d/%y, %I:%M %p",  # US 12h
            "%Y-%m-%d %H:%M",      # ISO
            "%d/%m/%y %H:%M",      # BR ano curto
        ]

        date_str = date_str.strip()
        for fmt in formats:
            try:
                return datetime.strptime(date_str, fmt)
            except ValueError:
                continue
        return None

    def extract_tag(self, text: str) -> tuple[Optional[str], Optional[str]]:
        """Extrai tag e conteudo de uma linha"""
        text = text.strip()

        for pattern in self.TAG_PATTERNS:
            match = re.match(pattern, text, re.IGNORECASE)
            if match:
                potential_tag = match.group(1).lower()
                content = match.group(2).strip()

                # Verificar se e uma tag conhecida ou alias
                if potential_tag in ALIAS_MAP:
                    return ALIAS_MAP[potential_tag], content

        return None, None

    def auto_detect_content(self, text: str) -> tuple[Optional[str], dict]:
        """Detecta automaticamente o tipo de conteudo"""
        metadata = {}

        # URL
        url_match = re.search(r'https?://[^\s]+', text)
        if url_match:
            metadata['url'] = url_match.group()
            # YouTube
            if 'youtube.com' in text or 'youtu.be' in text:
                return 'video', metadata
            # Vagas
            if any(site in text for site in ['linkedin.com/jobs', 'gupy.io', 'vagas.com', 'indeed.com', 'glassdoor.com', 'catho.com.br', 'infojobs.com.br']):
                return 'vaga', metadata
            # Podcasts
            if any(site in text for site in ['spotify.com/episode', 'podcasts.apple.com', 'anchor.fm']):
                return 'podcast', metadata
            # GitHub/GitLab
            if 'github.com' in text or 'gitlab.com' in text:
                return 'repo', metadata
            return 'link', metadata

        # Email
        email_match = re.search(r'[\w\.-]+@[\w\.-]+\.\w+', text)
        if email_match:
            metadata['email'] = email_match.group()
            return 'email', metadata

        # Telefone (padroes brasileiros e internacionais)
        phone_patterns = [
            r'\+?55\s?\d{2}\s?\d{4,5}[-\s]?\d{4}',  # Brasil com codigo
            r'\(\d{2}\)\s?\d{4,5}[-\s]?\d{4}',       # Brasil (XX) XXXXX-XXXX
            r'\d{2}\s?\d{4,5}[-\s]?\d{4}',           # Brasil sem DDD
            r'\+\d{1,3}\s?\d{6,14}',                  # Internacional
        ]
        for pattern in phone_patterns:
            phone_match = re.search(pattern, text)
            if phone_match:
                metadata['phone'] = phone_match.group()
                return 'telefone', metadata

        # PIX (chave aleatoria, CPF/CNPJ ou QR Code)
        if 'pix' in text.lower() or re.search(r'[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}', text.lower()):
            return 'pix', metadata
        if text.startswith('00020101021'):  # QR Code PIX
            return 'pix', metadata

        return None, metadata

    def parse_message(self, date: datetime, sender: str, text: str) -> Optional[ParsedItem]:
        """Parseia uma unica mensagem"""

        # Ignorar mensagens de sistema
        system_messages = ['<Mídia oculta>', '<Media omitted>', 'Mensagem apagada', 'This message was deleted']
        if any(msg in text for msg in system_messages):
            return None

        # Tentar extrair tag explicita
        tag, content = self.extract_tag(text)

        if tag and content:
            return ParsedItem(
                tag=tag,
                content=content,
                raw_message=text,
                date=date
            )

        # Auto-detectar se habilitado
        if self.detect_auto:
            auto_tag, metadata = self.auto_detect_content(text)
            if auto_tag:
                return ParsedItem(
                    tag=auto_tag,
                    content=text,
                    raw_message=text,
                    date=date,
                    metadata=metadata
                )

        return None

    def parse_file(self, filepath: str) -> ParseResult:
        """Parseia arquivo de chat exportado do WhatsApp"""

        filepath = Path(filepath)

        # Tentar diferentes encodings
        encodings = ['utf-8', 'utf-8-sig', 'latin-1', 'cp1252']
        content = None

        for encoding in encodings:
            try:
                content = filepath.read_text(encoding=encoding)
                break
            except UnicodeDecodeError:
                continue

        if content is None:
            self.errors.append(f"Nao foi possivel ler o arquivo: {filepath}")
            return self._build_result()

        # Processar linhas
        lines = content.split('\n')
        current_date = None
        current_sender = None
        current_message = []

        for line in lines:
            # Tentar match de nova mensagem
            match = re.match(self.MESSAGE_PATTERN, line)

            if match:
                # Processar mensagem anterior se existir
                if current_message:
                    full_message = '\n'.join(current_message)
                    self._process_message(current_date, current_sender, full_message)

                # Iniciar nova mensagem
                date_str, sender, text = match.groups()
                current_date = self.parse_date(date_str)
                current_sender = sender.strip()
                current_message = [text] if text else []

            elif current_message is not None and line.strip():
                # Continuacao de mensagem multilinha
                current_message.append(line)

        # Processar ultima mensagem
        if current_message:
            full_message = '\n'.join(current_message)
            self._process_message(current_date, current_sender, full_message)

        return self._build_result()

    def _process_message(self, date: datetime, sender: str, text: str):
        """Processa uma mensagem completa"""
        if not text or not date:
            return

        item = self.parse_message(date, sender, text)

        if item:
            self.items.append(item)
            self.stats[item.tag] += 1
        else:
            # Guardar mensagens nao categorizadas (exceto vazias e sistema)
            text_clean = text.strip()
            if text_clean and '<Mídia oculta>' not in text_clean:
                self.untagged.append({
                    'date': date.isoformat() if date else None,
                    'content': text_clean
                })

    def _build_result(self) -> ParseResult:
        """Constroi resultado final"""
        return ParseResult(
            items=self.items,
            stats=dict(self.stats),
            untagged=self.untagged,
            errors=self.errors
        )


# ============================================================
# EXPORTADORES
# ============================================================

def export_json(result: ParseResult, output_path: str):
    """Exporta resultado para JSON"""
    data = {
        "metadata": {
            "generated_at": datetime.now().isoformat(),
            "total_items": len(result.items),
            "total_untagged": len(result.untagged),
            "stats": result.stats
        },
        "items": [],
        "untagged": result.untagged,
        "errors": result.errors
    }

    # Agrupar por tag
    by_tag = defaultdict(list)
    for item in result.items:
        by_tag[item.tag].append({
            "content": item.content,
            "date": item.date.isoformat() if item.date else None,
            "metadata": item.metadata
        })

    data["items"] = dict(by_tag)

    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    print(f"✅ Exportado para: {output_path}")


def export_csv(result: ParseResult, output_path: str):
    """Exporta resultado para CSV"""
    with open(output_path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['Data', 'Tag', 'Emoji', 'Conteudo', 'Metadata'])

        for item in sorted(result.items, key=lambda x: x.date or datetime.min):
            writer.writerow([
                item.date.strftime('%d/%m/%Y %H:%M') if item.date else '',
                item.tag,
                item.emoji,
                item.content,
                json.dumps(item.metadata) if item.metadata else ''
            ])

    print(f"✅ Exportado para: {output_path}")


def export_markdown(result: ParseResult, output_path: str):
    """Exporta resultado para Markdown"""
    lines = [
        "# 📱 Analise de Anotacoes do WhatsApp",
        "",
        f"*Gerado em: {datetime.now().strftime('%d/%m/%Y %H:%M')}*",
        "",
        "---",
        "",
        "## 📊 Estatisticas",
        "",
        "| Tag | Quantidade |",
        "|-----|------------|",
    ]

    for tag, count in sorted(result.stats.items(), key=lambda x: -x[1]):
        emoji = TAGS_CONFIG.get(tag, {}).get('emoji', '📌')
        lines.append(f"| {emoji} {tag} | {count} |")

    lines.extend(["", "---", ""])

    # Agrupar por tag
    by_tag = defaultdict(list)
    for item in result.items:
        by_tag[item.tag].append(item)

    for tag in sorted(by_tag.keys()):
        items = by_tag[tag]
        config = TAGS_CONFIG.get(tag, {})
        emoji = config.get('emoji', '📌')
        desc = config.get('description', tag)

        lines.extend([
            f"## {emoji} {tag.capitalize()} - {desc}",
            "",
        ])

        for item in sorted(items, key=lambda x: x.date or datetime.min):
            date_str = item.date.strftime('%d/%m/%Y') if item.date else 'N/A'
            lines.append(f"- **[{date_str}]** {item.content}")

        lines.extend(["", ""])

    with open(output_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines))

    print(f"✅ Exportado para: {output_path}")


# ============================================================
# CLI
# ============================================================

def print_summary(result: ParseResult):
    """Imprime resumo no terminal"""
    print("\n" + "="*60)
    print("📱 ANALISE DE ANOTACOES DO WHATSAPP")
    print("="*60)

    print(f"\n📊 Total de itens categorizados: {len(result.items)}")
    print(f"❓ Mensagens nao categorizadas: {len(result.untagged)}")

    if result.stats:
        print("\n📈 Por categoria:")
        for tag, count in sorted(result.stats.items(), key=lambda x: -x[1]):
            emoji = TAGS_CONFIG.get(tag, {}).get('emoji', '📌')
            print(f"   {emoji} {tag}: {count}")

    if result.errors:
        print(f"\n⚠️ Erros: {len(result.errors)}")
        for err in result.errors:
            print(f"   - {err}")

    print("\n" + "="*60)


def print_tags_help():
    """Imprime guia de tags disponiveis"""
    print("\n" + "="*60)
    print("📋 TAGS DISPONIVEIS")
    print("="*60)
    print("\nUse estas tags no inicio das suas mensagens no WhatsApp:\n")

    # Agrupar por categoria
    categories = {
        "🔐 Credenciais e Seguranca": ["senha", "token", "codigo", "pin"],
        "🔗 Links e Recursos": ["link", "video", "artigo", "podcast", "tutorial", "documentacao"],
        "📚 Aprendizado": ["estudar", "curso", "livro", "aula", "workshop"],
        "💼 Trabalho e Carreira": ["vaga", "projeto", "tarefa", "reuniao", "deadline", "meta", "feedback"],
        "📞 Contatos": ["telefone", "email", "endereco", "perfil"],
        "💰 Financas": ["pagar", "receber", "pix", "investimento", "orcamento"],
        "📝 Pessoal": ["lembrete", "comprar", "receita", "aniversario", "presente", "rotina"],
        "🎬 Entretenimento": ["assistir", "musica", "jogar", "ler", "evento"],
        "💊 Saude": ["saude", "exercicio", "dieta", "mental", "sono"],
        "✈️ Viagem": ["viagem", "reserva", "passeio"],
        "💻 Tecnologia": ["bug", "feature", "config", "comando", "repo"],
        "📌 Outros": ["importante", "ideia", "citacao", "referencia"],
    }

    for category, tags in categories.items():
        print(f"\n{category}")
        print("-" * 40)
        for tag in tags:
            if tag in TAGS_CONFIG:
                config = TAGS_CONFIG[tag]
                emoji = config['emoji']
                aliases = config.get('aliases', [])[:3]  # Mostrar ate 3 aliases
                alias_str = f" ({', '.join(aliases)})" if aliases else ""
                print(f"  {emoji} {tag}{alias_str}")

    print("\n" + "="*60)
    print("\n💡 FORMATOS ACEITOS:")
    print("   tag: conteudo")
    print("   #tag conteudo")
    print("   [tag] conteudo")
    print("   tag -> conteudo")
    print("\n")


def main():
    parser = argparse.ArgumentParser(
        description='Parser de mensagens do WhatsApp com tags',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Exemplos de uso:
  python parser.py chat.txt
  python parser.py chat.txt --output json
  python parser.py chat.txt --output csv --no-auto-detect
  python parser.py --tags  # Mostrar tags disponiveis
        """
    )

    parser.add_argument('file', nargs='?', help='Arquivo de chat exportado do WhatsApp (.txt)')
    parser.add_argument('--output', '-o', choices=['json', 'csv', 'md', 'all'],
                        default='json', help='Formato de saida (default: json)')
    parser.add_argument('--no-auto-detect', action='store_true',
                        help='Desabilitar deteccao automatica de conteudo')
    parser.add_argument('--tags', action='store_true',
                        help='Mostrar lista de tags disponiveis')
    parser.add_argument('--output-dir', '-d', default='.',
                        help='Diretorio de saida (default: atual)')

    args = parser.parse_args()

    if args.tags:
        print_tags_help()
        return

    if not args.file:
        parser.print_help()
        return

    # Verificar se arquivo existe
    if not Path(args.file).exists():
        print(f"❌ Arquivo nao encontrado: {args.file}")
        return

    # Parsear
    print(f"🔄 Processando: {args.file}")
    wp_parser = WhatsAppParser(detect_auto=not args.no_auto_detect)
    result = wp_parser.parse_file(args.file)

    # Mostrar resumo
    print_summary(result)

    # Exportar
    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    base_name = Path(args.file).stem

    if args.output in ['json', 'all']:
        export_json(result, output_dir / f"{base_name}_parsed.json")

    if args.output in ['csv', 'all']:
        export_csv(result, output_dir / f"{base_name}_parsed.csv")

    if args.output in ['md', 'all']:
        export_markdown(result, output_dir / f"{base_name}_parsed.md")


if __name__ == "__main__":
    main()
