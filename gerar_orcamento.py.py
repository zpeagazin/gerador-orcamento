"""
Gerador de Orçamentos — Design Ultra Premium
Autor: Bart · zpeagazin
"""

from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import cm, mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from datetime import datetime, timedelta
import os, math

# ══════════════════════════════════════════════════════
#  CONFIG — edite aqui
# ══════════════════════════════════════════════════════
FREELANCER = {
    "nome":     "Bart",
    "titulo":   "Designer & Desenvolvedor Python",
    "email":    "bart@zpeagazin.com",
    "telefone": "(31) 9 9999-9999",
    "site":     "github.com/zpeagazin",
    "cidade":   "Belo Horizonte, MG",
}

# Paleta
INK       = colors.HexColor("#0C0C0E")   # quase preto
INK2      = colors.HexColor("#1A1A24")   # escuro card
ELECTRIC  = colors.HexColor("#3B6EFA")   # azul elétrico
NEON      = colors.HexColor("#00E5C3")   # verde neon accent
SMOKE     = colors.HexColor("#F4F5F9")   # fundo suave
MIST      = colors.HexColor("#E8EAF2")   # borda suave
STONE     = colors.HexColor("#8B90A7")   # texto secundário
WHITE     = colors.HexColor("#FFFFFF")
GOLD      = colors.HexColor("#F5A623")   # destaque especial


def fmt_brl(v):
    return f"R$ {v:,.2f}".replace(",","X").replace(".",",").replace("X",".")

def draw_rounded_rect(c, x, y, w, h, r, fill_color=None, stroke_color=None, stroke_width=0.5):
    c.saveState()
    if fill_color:
        c.setFillColor(fill_color)
    if stroke_color:
        c.setStrokeColor(stroke_color)
        c.setLineWidth(stroke_width)
    p = c.beginPath()
    p.moveTo(x + r, y)
    p.lineTo(x + w - r, y)
    p.arcTo(x + w - 2*r, y, x + w, y + 2*r, -90, 90)
    p.lineTo(x + w, y + h - r)
    p.arcTo(x + w - 2*r, y + h - 2*r, x + w, y + h, 0, 90)
    p.lineTo(x + r, y + h)
    p.arcTo(x, y + h - 2*r, x + 2*r, y + h, 90, 90)
    p.lineTo(x, y + r)
    p.arcTo(x, y, x + 2*r, y + 2*r, 180, 90)
    p.close()
    if fill_color and stroke_color:
        c.drawPath(p, fill=1, stroke=1)
    elif fill_color:
        c.drawPath(p, fill=1, stroke=0)
    elif stroke_color:
        c.drawPath(p, fill=0, stroke=1)
    c.restoreState()

def draw_tag(c, x, y, text, bg, fg, font_size=7):
    """Desenha uma tag/badge arredondada."""
    c.saveState()
    c.setFont("Helvetica-Bold", font_size)
    tw = c.stringWidth(text, "Helvetica-Bold", font_size)
    pad = 5
    draw_rounded_rect(c, x, y - 2, tw + pad*2, font_size + 5, 3, fill_color=bg)
    c.setFillColor(fg)
    c.drawString(x + pad, y + 1.5, text)
    c.restoreState()
    return tw + pad*2 + 4

def gerar_orcamento(cliente, servicos, numero=None, validade_dias=15,
                    desconto=0.0, forma_pagamento="PIX"):

    if numero is None:
        numero = datetime.now().strftime("%y%m%d%H%M")

    os.makedirs("orcamentos", exist_ok=True)
    path = f"orcamentos/orcamento_{numero}.pdf"

    W, H = A4
    c = canvas.Canvas(path, pagesize=A4)

    # ─────────────────────────────────────────
    # FUNDO GERAL
    # ─────────────────────────────────────────
    c.setFillColor(SMOKE)
    c.rect(0, 0, W, H, fill=1, stroke=0)

    # ─────────────────────────────────────────
    # HEADER BLOCK — topo escuro full-width
    # ─────────────────────────────────────────
    header_h = 7.2*cm
    c.setFillColor(INK)
    c.rect(0, H - header_h, W, header_h, fill=1, stroke=0)

    # Linha neon no topo do header
    c.setFillColor(ELECTRIC)
    c.rect(0, H - 3, W * 0.6, 3, fill=1, stroke=0)
    c.setFillColor(NEON)
    c.rect(W * 0.6, H - 3, W * 0.4, 3, fill=1, stroke=0)

    # Grid decorativo sutil no header
    c.saveState()
    c.setStrokeColor(colors.HexColor("#1E1E2E"))
    c.setLineWidth(0.4)
    for i in range(0, int(W), 28):
        c.line(i, H - header_h, i, H)
    for j in range(int(H - header_h), int(H), 28):
        c.line(0, j, W, j)
    c.restoreState()

    # Círculo decorativo grande
    c.saveState()
    c.setFillColor(colors.HexColor("#141420"))
    c.circle(W - 3*cm, H - header_h/2, 4.5*cm, fill=1, stroke=0)
    c.setFillColor(colors.HexColor("#0F0F1A"))
    c.circle(W - 3*cm, H - header_h/2, 3.2*cm, fill=1, stroke=0)
    c.restoreState()

    # Número do orçamento dentro do círculo
    c.saveState()
    c.setFillColor(ELECTRIC)
    c.setFont("Helvetica-Bold", 8)
    c.drawCentredString(W - 3*cm, H - header_h/2 + 0.9*cm, "ORÇAMENTO")
    c.setFillColor(WHITE)
    c.setFont("Helvetica-Bold", 28)
    c.drawCentredString(W - 3*cm, H - header_h/2 - 0.2*cm, f"#{numero}")
    c.setFillColor(STONE)
    c.setFont("Helvetica", 7.5)
    c.drawCentredString(W - 3*cm, H - header_h/2 - 1.1*cm, datetime.now().strftime("%d/%m/%Y"))
    c.restoreState()

    # Nome e título no header
    c.setFillColor(WHITE)
    c.setFont("Helvetica-Bold", 26)
    c.drawString(1.5*cm, H - 2.3*cm, FREELANCER["nome"].upper())

    # Tag título
    draw_tag(c, 1.5*cm, H - 3.1*cm, FREELANCER["titulo"], ELECTRIC, WHITE, 8)

    # Contatos no header
    c.setFont("Helvetica", 8)
    c.setFillColor(STONE)
    contacts = f"{FREELANCER['email']}   ·   {FREELANCER['telefone']}   ·   {FREELANCER['site']}"
    c.drawString(1.5*cm, H - 4.5*cm, contacts)

    # Pills de info rápida
    pills = [
        (f"📅 Válido até {(datetime.now()+timedelta(days=validade_dias)).strftime('%d/%m/%Y')}", ELECTRIC, WHITE),
        (f"💳 {forma_pagamento}", INK2, NEON),
    ]
    px = 1.5*cm
    for text, bg, fg in pills:
        pw = draw_tag(c, px, H - 5.6*cm, text, bg, fg, 8)
        px += pw + 0.2*cm

    # ─────────────────────────────────────────
    # SEÇÃO CLIENTE
    # ─────────────────────────────────────────
    y = H - header_h - 0.8*cm

    # Card cliente
    card_x, card_w = 1.2*cm, W - 2.4*cm
    card_h = 3.2*cm

    draw_rounded_rect(c, card_x, y - card_h, card_w, card_h, 8, fill_color=WHITE,
                      stroke_color=MIST, stroke_width=1)

    # Borda esquerda colorida
    c.setFillColor(ELECTRIC)
    c.roundRect(card_x, y - card_h, 4, card_h, 2, fill=1, stroke=0)

    # Label seção
    c.setFillColor(STONE)
    c.setFont("Helvetica-Bold", 7)
    c.drawString(card_x + 0.5*cm, y - 0.45*cm, "PARA")

    # Nome do cliente grande
    c.setFillColor(INK)
    c.setFont("Helvetica-Bold", 16)
    c.drawString(card_x + 0.5*cm, y - 1.15*cm, cliente.get("nome", "—"))

    # Info do cliente em linha
    c.setFont("Helvetica", 8.5)
    c.setFillColor(STONE)
    cli_info = []
    if cliente.get("empresa"):  cli_info.append(cliente["empresa"])
    if cliente.get("email"):    cli_info.append(cliente["email"])
    if cliente.get("telefone"): cli_info.append(cliente["telefone"])
    if cliente.get("cidade"):   cli_info.append(cliente["cidade"])
    c.drawString(card_x + 0.5*cm, y - 1.8*cm, "   ·   ".join(cli_info))

    y -= card_h + 0.6*cm

    # ─────────────────────────────────────────
    # TABELA DE SERVIÇOS
    # ─────────────────────────────────────────
    # Header da tabela
    th = 0.75*cm
    draw_rounded_rect(c, card_x, y - th, card_w, th, 6, fill_color=INK)

    cols = [card_x + 0.4*cm, card_x + card_w*0.52, card_x + card_w*0.68, card_x + card_w*0.82]
    headers = ["SERVIÇO / DESCRIÇÃO", "QTD", "VALOR UNIT.", "TOTAL"]
    aligns  = ["L", "C", "R", "R"]

    c.setFillColor(STONE)
    c.setFont("Helvetica-Bold", 7.5)
    for i, (hx, htxt, align) in enumerate(zip(cols, headers, aligns)):
        if align == "R":
            tw = c.stringWidth(htxt, "Helvetica-Bold", 7.5)
            if i == 3:
                c.drawString(card_x + card_w - 0.4*cm - tw, y - th + 0.25*cm, htxt)
            else:
                col_right = cols[i+1] if i+1 < len(cols) else card_x + card_w
                c.drawString(col_right - tw - 0.2*cm, y - th + 0.25*cm, htxt)
        elif align == "C":
            col_right = cols[i+1] if i+1 < len(cols) else card_x + card_w
            cx = (hx + col_right) / 2
            tw = c.stringWidth(htxt, "Helvetica-Bold", 7.5)
            c.drawString(cx - tw/2, y - th + 0.25*cm, htxt)
        else:
            c.drawString(hx, y - th + 0.25*cm, htxt)

    y -= th

    # Linhas de serviço
    subtotal = 0.0
    row_h = 1.05*cm

    for idx, s in enumerate(servicos):
        qtd   = s.get("quantidade", 1)
        unit  = s.get("valor_unitario", 0.0)
        total = qtd * unit
        subtotal += total

        bg = WHITE if idx % 2 == 0 else colors.HexColor("#F8F9FD")

        # Fundo da linha
        if idx == len(servicos) - 1:
            draw_rounded_rect(c, card_x, y - row_h, card_w, row_h, 0, fill_color=bg,
                              stroke_color=MIST, stroke_width=0.5)
            # arredonda só embaixo
            c.setFillColor(bg)
            c.roundRect(card_x, y - row_h, card_w, row_h, 8, fill=1, stroke=0)
            c.setFillColor(bg)
            c.rect(card_x, y - row_h/2, card_w, row_h/2, fill=1, stroke=0)
        else:
            c.setFillColor(bg)
            c.rect(card_x, y - row_h, card_w, row_h, fill=1, stroke=0)

        c.setStrokeColor(MIST)
        c.setLineWidth(0.5)
        c.line(card_x, y - row_h, card_x + card_w, y - row_h)

        # Borda esquerda colorida alternada
        accent = ELECTRIC if idx % 2 == 0 else NEON
        c.setFillColor(accent)
        c.rect(card_x, y - row_h, 3, row_h, fill=1, stroke=0)

        # Categoria tag
        cat = s.get("categoria", "")
        desc_x = cols[0]
        if cat:
            tag_w = draw_tag(c, desc_x, y - 0.38*cm, cat.upper(),
                             colors.HexColor("#EEF2FF"), ELECTRIC, 6.5)
            desc_x_text = desc_x
        else:
            desc_x_text = desc_x

        # Descrição
        c.setFillColor(INK)
        c.setFont("Helvetica-Bold", 8.5)
        desc = s["descricao"]
        max_w = cols[1] - desc_x - 0.3*cm
        # trunca se muito longo
        while c.stringWidth(desc, "Helvetica-Bold", 8.5) > max_w and len(desc) > 10:
            desc = desc[:-4] + "..."
        c.drawString(desc_x, y - (0.58 if cat else 0.45)*cm, desc)

        # Qtd (centro)
        c.setFont("Helvetica", 9)
        c.setFillColor(INK)
        qtd_str = str(qtd)
        col2_center = (cols[1] + cols[2]) / 2
        tw = c.stringWidth(qtd_str, "Helvetica", 9)
        c.drawString(col2_center - tw/2, y - 0.5*cm, qtd_str)

        # Unit
        c.setFont("Helvetica", 9)
        unit_str = fmt_brl(unit)
        tw = c.stringWidth(unit_str, "Helvetica", 9)
        c.drawString(cols[2] + (cols[3]-cols[2])/2 - tw/2, y - 0.5*cm, unit_str)

        # Total (bold direita)
        c.setFont("Helvetica-Bold", 9)
        c.setFillColor(ELECTRIC if total > 0 else STONE)
        total_str = fmt_brl(total)
        tw = c.stringWidth(total_str, "Helvetica-Bold", 9)
        c.drawString(card_x + card_w - 0.4*cm - tw, y - 0.5*cm, total_str)

        y -= row_h

    # ─────────────────────────────────────────
    # BLOCO DE TOTAIS
    # ─────────────────────────────────────────
    y -= 0.5*cm

    desconto_val = subtotal * (desconto / 100)
    total_final  = subtotal - desconto_val

    tot_w = 8*cm
    tot_x = card_x + card_w - tot_w

    # Subtotal
    c.setFillColor(STONE)
    c.setFont("Helvetica", 9)
    c.drawString(tot_x, y, "Subtotal")
    c.setFillColor(INK)
    c.setFont("Helvetica", 9)
    tw = c.stringWidth(fmt_brl(subtotal), "Helvetica", 9)
    c.drawString(card_x + card_w - 0.4*cm - tw, y, fmt_brl(subtotal))
    y -= 0.55*cm

    # Desconto
    if desconto > 0:
        c.setFillColor(colors.HexColor("#16A34A"))
        c.setFont("Helvetica", 9)
        c.drawString(tot_x, y, f"Desconto ({desconto:.0f}%)")
        desc_str = f"- {fmt_brl(desconto_val)}"
        tw = c.stringWidth(desc_str, "Helvetica", 9)
        c.drawString(card_x + card_w - 0.4*cm - tw, y, desc_str)
        y -= 0.55*cm

    # Linha separadora
    c.setStrokeColor(ELECTRIC)
    c.setLineWidth(1.5)
    c.line(tot_x, y + 0.1*cm, card_x + card_w, y + 0.1*cm)
    y -= 0.6*cm

    # Total final — card especial
    draw_rounded_rect(c, tot_x - 0.3*cm, y - 0.9*cm, tot_w + 0.3*cm, 1.35*cm, 8,
                      fill_color=INK)
    c.setFillColor(NEON)
    c.setFont("Helvetica-Bold", 9)
    c.drawString(tot_x + 0.2*cm, y - 0.25*cm, "TOTAL")
    c.setFillColor(WHITE)
    c.setFont("Helvetica-Bold", 18)
    tw = c.stringWidth(fmt_brl(total_final), "Helvetica-Bold", 18)
    c.drawString(card_x + card_w - 0.5*cm - tw, y - 0.65*cm, fmt_brl(total_final))

    y -= 1.5*cm

    # ─────────────────────────────────────────
    # OBSERVAÇÕES
    # ─────────────────────────────────────────
    obs = cliente.get("observacoes", "")
    if obs and y > 3.5*cm:
        y -= 0.3*cm
        draw_rounded_rect(c, card_x, y - 2.4*cm, card_w, 2.4*cm, 8,
                          fill_color=WHITE, stroke_color=MIST, stroke_width=1)
        c.setFillColor(GOLD)
        c.rect(card_x, y - 2.4*cm, 4, 2.4*cm, fill=1, stroke=0)
        c.setFillColor(STONE)
        c.setFont("Helvetica-Bold", 7)
        c.drawString(card_x + 0.5*cm, y - 0.45*cm, "OBSERVAÇÕES")
        c.setFillColor(INK)
        c.setFont("Helvetica", 8.5)
        # quebra de linha manual
        words = obs.split()
        line, lines = [], []
        for w in words:
            test = " ".join(line + [w])
            if c.stringWidth(test, "Helvetica", 8.5) < card_w - 1.5*cm:
                line.append(w)
            else:
                lines.append(" ".join(line))
                line = [w]
        if line: lines.append(" ".join(line))
        for li, txt in enumerate(lines[:3]):
            c.drawString(card_x + 0.5*cm, y - 0.85*cm - li*0.45*cm, txt)

    # ─────────────────────────────────────────
    # RODAPÉ
    # ─────────────────────────────────────────
    footer_h = 1.6*cm
    c.setFillColor(INK)
    c.rect(0, 0, W, footer_h, fill=1, stroke=0)

    # Linha neon no rodapé
    c.setFillColor(ELECTRIC)
    c.rect(0, footer_h - 2, W * 0.4, 2, fill=1, stroke=0)
    c.setFillColor(NEON)
    c.rect(W * 0.4, footer_h - 2, W * 0.6, 2, fill=1, stroke=0)

    c.setFillColor(STONE)
    c.setFont("Helvetica", 7.5)
    c.drawString(1.5*cm, 0.55*cm,
        f"Gerado em {datetime.now().strftime('%d/%m/%Y às %H:%M')}   ·   {FREELANCER['email']}   ·   {FREELANCER['site']}")
    c.setFillColor(ELECTRIC)
    c.setFont("Helvetica-Bold", 7.5)
    tw = c.stringWidth(f"#{numero}", "Helvetica-Bold", 7.5)
    c.drawString(W - 1.5*cm - tw, 0.55*cm, f"#{numero}")

    c.save()
    print(f"✅ PDF gerado → {path}")
    return path


# ══════════════════════════════════════════════════════
#  EXEMPLO
# ══════════════════════════════════════════════════════
if __name__ == "__main__":
    cliente = {
        "nome":        "Maria Silva",
        "email":       "maria@docesdamaria.com.br",
        "empresa":     "Doces da Maria",
        "telefone":    "(31) 9 8888-7777",
        "cidade":      "Belo Horizonte, MG",
        "observacoes": "50% na aprovação e 50% na entrega. Prazo: 10 dias úteis. Inclui 2 rodadas de revisão por entregável.",
    }

    servicos = [
        {"categoria": "Design",      "descricao": "Identidade visual completa (logo, paleta, tipografia, manual de marca)", "quantidade": 1,  "valor_unitario": 650.00},
        {"categoria": "Web",         "descricao": "Landing page responsiva com formulário de contato integrado",            "quantidade": 1,  "valor_unitario": 800.00},
        {"categoria": "Social",      "descricao": "Pack de 15 templates editáveis para Instagram (feed + stories)",         "quantidade": 1,  "valor_unitario": 300.00},
        {"categoria": "Automação",   "descricao": "Bot de confirmação de pedidos via Telegram",                             "quantidade": 1,  "valor_unitario": 450.00},
        {"categoria": "Suporte",     "descricao": "Suporte técnico pós-entrega (30 dias)",                                  "quantidade": 1,  "valor_unitario": 0.00},
    ]

    gerar_orcamento(
        cliente, servicos,
        numero="001",
        validade_dias=15,
        desconto=10,
        forma_pagamento="PIX (50% + 50%)",
    )
