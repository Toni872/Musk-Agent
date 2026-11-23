"""PDF exports (ReportLab): branded, colour-coded operator reports.

Spanish (es-ES) content, WinAnsi-encoded standard fonts (Helvetica), so accents
render without embedding a Unicode font. Emoji are removed from PDF text because
Helvetica renders them as missing-glyph boxes; the live chat keeps them. Every
dynamic string is HTML-escaped before it reaches Paragraph markup.
"""

from __future__ import annotations

import re
from html import escape
from io import BytesIO

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import cm
from reportlab.pdfgen import canvas
from reportlab.platypus import (
    Flowable,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

from app.agent import HandoffContext
from app.models import HandoffOut, LeadProfileOut, ReportPayload

_MUSK_BLACK = colors.HexColor("#161616")
_MUSK_PURPLE = colors.HexColor("#5A14F0")
_MUSK_LIME = colors.HexColor("#A8CB00")
_MUSK_MAGENTA = colors.HexColor("#D2167A")
_MUSK_GRAY = colors.HexColor("#C4C4C4")
_MUSK_PAPER = colors.HexColor("#F4F4F2")
_MUSK_LILAC = colors.HexColor("#F0EAFB")
_MUSK_SOFT = colors.HexColor("#EDEDED")
_MUSK_MUTED = colors.HexColor("#6B6B6B")

_EMOJI_RE = re.compile("[\U0001F000-\U0001FAFF\u2600-\u27BF\uFE0F\u200D]")
_CONTENT_WIDTH = 17 * cm

_ROLE_LABELS = {
    "lead": "LEAD",
    "agent": "AGENTE",
    "diagnostic": "OPERADOR",
    "info": "AVISO",
}
_BUCKET_LABELS = {"ilocalizable": "ilocalizables", "no_comprador": "no compradores"}
_REASON_LABELS = {
    "human_requested": "Pidió hablar con una persona",
    "call_accepted": "Aceptó una llamada",
    "complaint": "Mostró enfado o hizo una queja",
    "sensitive_topic": "Mencionó un tema sensible",
    "low_confidence": "Sin respuesta aprobada",
}
_KIND_LABELS = {
    "kb": "RECUPERACIÓN",
    "reply": "RESPUESTA",
    "handoff": "AVISO",
    "stop": "PARADA",
    "doubt": "DUDA",
}


def _pdf_safe(value: str) -> str:
    """Drop emoji and normalize whitespace so Helvetica never prints boxes."""
    cleaned = _EMOJI_RE.sub("", value)
    cleaned = re.sub(r"\s+([.,;:!?\)])", r"\1", cleaned)
    return re.sub(r"\s{2,}", " ", cleaned).strip()


def _markup(value: str) -> str:
    """Escape dynamic text and keep explicit line breaks in Paragraph markup."""
    return escape(_pdf_safe(value)).replace("\n", "<br/>")


def _report_styles() -> dict[str, ParagraphStyle]:
    """Return the shared MUSK palette and typography for both PDF exports."""
    base = ParagraphStyle(
        "base",
        fontName="Helvetica",
        fontSize=9,
        leading=13,
        textColor=_MUSK_BLACK,
    )
    return {
        "title": ParagraphStyle(
            "title",
            parent=base,
            fontName="Helvetica-Bold",
            fontSize=17,
            leading=21,
            textColor=_MUSK_PAPER,
            backColor=_MUSK_BLACK,
            borderPadding=9,
            spaceAfter=8,
        ),
        # Editorial section heading: a small numbered chip plus a thin rule.
        # No full-width colour block, so long headings never crowd the body.
        "section": ParagraphStyle(
            "section",
            parent=base,
            fontName="Helvetica-Bold",
            fontSize=11,
            leading=14,
            textColor=_MUSK_PURPLE,
        ),
        "section_number": ParagraphStyle(
            "section_number",
            parent=base,
            fontName="Helvetica-Bold",
            fontSize=10,
            leading=12,
            textColor=_MUSK_PAPER,
            alignment=TA_CENTER,
        ),
        "normal": ParagraphStyle("normal", parent=base),
        "muted": ParagraphStyle("muted", parent=base, textColor=_MUSK_MUTED),
        "meta_label": ParagraphStyle(
            "meta_label",
            parent=base,
            fontName="Helvetica-Bold",
            fontSize=8,
            leading=10,
            textColor=_MUSK_BLACK,
            alignment=TA_CENTER,
        ),
        "meta_value": ParagraphStyle(
            "meta_value",
            parent=base,
            fontName="Helvetica-Bold",
            fontSize=12,
            leading=15,
            textColor=_MUSK_BLACK,
            alignment=TA_CENTER,
        ),
        # Message bubbles use a slim colour bar and light fills. Dark text on
        # light paper is easier to read in long reports than inverted blocks.
        "bubble_lead": ParagraphStyle(
            "bubble_lead",
            parent=base,
            textColor=_MUSK_BLACK,
            backColor=_MUSK_LILAC,
        ),
        "bubble_agent": ParagraphStyle(
            "bubble_agent",
            parent=base,
            textColor=_MUSK_BLACK,
            backColor=_MUSK_SOFT,
        ),
        "callout": ParagraphStyle(
            "callout",
            parent=base,
            textColor=_MUSK_PURPLE,
            backColor=_MUSK_LILAC,
            borderColor=_MUSK_PURPLE,
            borderWidth=0.6,
            borderPadding=8,
            spaceAfter=6,
        ),
        "table_head": ParagraphStyle(
            "table_head",
            parent=base,
            fontName="Helvetica-Bold",
            fontSize=8,
            leading=10,
            textColor=_MUSK_BLACK,
            backColor=_MUSK_SOFT,
        ),
        # Key/value tables have no dark header row: labels must stay dark on the
        # light paper background, or they disappear from the rendered report.
        "table_label": ParagraphStyle(
            "table_label",
            parent=base,
            fontName="Helvetica-Bold",
            fontSize=8,
            leading=10,
            textColor=_MUSK_BLACK,
        ),
        "table_body": ParagraphStyle(
            "table_body",
            parent=base,
            fontSize=8,
            leading=11,
            textColor=_MUSK_BLACK,
        ),
    }


def _section(number: int, label: str, styles: dict[str, ParagraphStyle]) -> Flowable:
    """Render a numbered section with a chip and a fine rule, not a colour slab."""
    table = Table(
        [
            [
                Paragraph(f"{number:02d}", styles["section_number"]),
                Paragraph(_markup(label), styles["section"]),
            ]
        ],
        colWidths=[1.05 * cm, _CONTENT_WIDTH - 1.05 * cm],
    )
    table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (0, 0), _MUSK_PURPLE),
                ("TEXTCOLOR", (0, 0), (0, 0), _MUSK_PAPER),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ("LEFTPADDING", (1, 0), (1, 0), 8),
                ("TOPPADDING", (0, 0), (-1, -1), 4),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
                ("LINEBELOW", (0, 0), (-1, -1), 0.6, _MUSK_PURPLE),
            ]
        )
    )
    table.spaceBefore = 12
    table.spaceAfter = 7
    return table


def _footer(pdf_canvas: canvas.Canvas, doc: SimpleDocTemplate) -> None:
    """Draw a fixed MUSK brand band and page number on every page."""
    pdf_canvas.saveState()
    pdf_canvas.setFillColor(_MUSK_BLACK)
    pdf_canvas.rect(0, 0, A4[0], 1.1 * cm, fill=1, stroke=0)
    pdf_canvas.setFont("Helvetica-Bold", 8)
    pdf_canvas.setFillColor(_MUSK_LIME)
    pdf_canvas.drawString(2 * cm, 0.38 * cm, "MUSK · INFORME OPERATIVO")
    pdf_canvas.setFont("Helvetica", 8)
    pdf_canvas.setFillColor(_MUSK_PAPER)
    pdf_canvas.drawRightString(A4[0] - 2 * cm, 0.38 * cm, f"Página {doc.page}")
    pdf_canvas.restoreState()


def _document(buffer: BytesIO, title: str) -> SimpleDocTemplate:
    return SimpleDocTemplate(
        buffer,
        pagesize=A4,
        title=title,
        leftMargin=2 * cm,
        rightMargin=2 * cm,
        topMargin=2 * cm,
        bottomMargin=2 * cm,
    )


def _grid_style(header_rows: int = 1) -> TableStyle:
    body = [
        ("BACKGROUND", (0, header_rows), (-1, -1), _MUSK_PAPER),
        ("ROWBACKGROUNDS", (0, header_rows), (-1, -1), [_MUSK_PAPER, _MUSK_SOFT]),
        ("GRID", (0, 0), (-1, -1), 0.4, _MUSK_GRAY),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]
    if header_rows <= 0:
        # No header row: never force a paper TEXTCOLOR over the whole table,
        # or the dark key labels become invisible on the light background.
        return TableStyle(body)
    header = [
        ("BACKGROUND", (0, 0), (-1, header_rows - 1), _MUSK_SOFT),
        ("TEXTCOLOR", (0, 0), (-1, header_rows - 1), _MUSK_BLACK),
    ]
    return TableStyle([*header, *body])


def _bucket_label(bucket: str) -> str:
    return _BUCKET_LABELS.get(bucket, bucket)


def _reason_label(reason: str) -> str:
    return _REASON_LABELS.get(reason, reason)


def _header(
    title: str, subtitle: str, styles: dict[str, ParagraphStyle]
) -> list[Flowable]:
    return [
        Paragraph(f"<font color='#A8CB00'>MUSK</font> · {_markup(title)}", styles["title"]),
        Paragraph(_markup(subtitle), styles["muted"]),
    ]


def build_handoff_pdf(handoff: HandoffContext) -> bytes:
    """Render the commercial handoff notice as a branded A4 PDF."""
    buffer = BytesIO()
    doc = _document(buffer, "Aviso de derivación — MUSK")
    styles = _report_styles()

    story: list[Flowable] = _header("Aviso de derivación", "Escuela Musk · aviso al comercial", styles)
    story.append(Spacer(1, 0.3 * cm))
    story.append(Paragraph(_reason_label(handoff.reason), styles["callout"]))

    data = [
        ["FORMACIÓN", _markup(handoff.formation)],
        ["CONTACTO", _markup(handoff.contact)],
        ["BOLSA DE ORIGEN", _markup(_bucket_label(handoff.bucket))],
        ["ÚLTIMO MENSAJE", _markup(handoff.last_message)],
    ]
    table = Table(
        [[Paragraph(label, styles["table_label"]), Paragraph(value, styles["table_body"])]
         for label, value in data],
        colWidths=[4.2 * cm, _CONTENT_WIDTH - 4.2 * cm],
    )
    table.setStyle(_grid_style(header_rows=0))
    story.append(table)
    story.append(_section(1, "Resumen operativo", styles))
    story.append(Paragraph(_markup(handoff.summary), styles["normal"]))

    if handoff.doubts:
        story.append(_section(2, "Dudas pendientes", styles))
        for doubt in handoff.doubts:
            story.append(Paragraph(f"• {_markup(doubt)}", styles["normal"]))

    doc.build(story, onFirstPage=_footer, onLaterPages=_footer)
    return buffer.getvalue()


def _message_bubble(
    index: int, role: str, text: str, styles: dict[str, ParagraphStyle]
) -> Flowable:
    """Render one message as a light card with a slim role-colour bar."""
    is_agent = role == "agent"
    label = _ROLE_LABELS.get(role, role.upper())
    style = styles["bubble_agent" if is_agent else "bubble_lead"]
    accent = _MUSK_LIME if is_agent else _MUSK_PURPLE
    body = Paragraph(
        f"<b>{_markup(label)} · {index:02d}</b><br/>{_markup(text)}", style
    )
    table = Table([["", body]], colWidths=[0.12 * cm, _CONTENT_WIDTH - 0.12 * cm])
    table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (0, 0), accent),
                ("BACKGROUND", (1, 0), (1, 0), style.backColor),
                ("BOX", (1, 0), (1, 0), 0.4, accent),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (1, 0), (1, 0), 9),
                ("RIGHTPADDING", (1, 0), (1, 0), 7),
                ("TOPPADDING", (0, 0), (-1, -1), 6),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
            ]
        )
    )
    table.spaceAfter = 7
    return table


def _meta_table(payload: ReportPayload, styles: dict[str, ParagraphStyle]) -> Table:
    stopped = "Sí" if payload.stopped else "No"
    labels = ["TURNOS", "ESTADO", "REGISTROS", "DUDAS"]
    values = [
        str(payload.turn_count),
        stopped,
        str(len(payload.records)),
        str(len(payload.doubts)),
    ]
    table = Table(
        [
            [Paragraph(label, styles["meta_label"]) for label in labels],
            [Paragraph(value, styles["meta_value"]) for value in values],
        ],
        colWidths=[_CONTENT_WIDTH / 4] * 4,
    )
    table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), _MUSK_SOFT),
                ("BACKGROUND", (0, 1), (-1, 1), _MUSK_PAPER),
                ("GRID", (0, 0), (-1, -1), 0.4, _MUSK_GRAY),
                ("LINEBELOW", (0, 0), (-1, 0), 0.8, _MUSK_PURPLE),
                ("TEXTCOLOR", (1, 1), (1, 1), _MUSK_MAGENTA if payload.stopped else _MUSK_PURPLE),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ("TOPPADDING", (0, 0), (-1, -1), 6),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
            ]
        )
    )
    return table


def _handoff_rows(
    handoff: HandoffOut | HandoffContext, styles: dict[str, ParagraphStyle]
) -> Table:
    rows = [
        ("MOTIVO", _reason_label(handoff.reason)),
        ("LEAD", handoff.lead_id),
        ("CONTACTO", handoff.contact or "-"),
        ("BOLSA / ORIGEN", _bucket_label(handoff.bucket)),
        ("DESTINATARIA", handoff.recipient or "-"),
        ("FORMACIÓN", handoff.formation or "-"),
        ("RESUMEN", handoff.summary or "-"),
    ]
    table = Table(
        [
            [Paragraph(label, styles["table_label"]), Paragraph(_markup(value), styles["table_body"])]
            for label, value in rows
        ],
        colWidths=[4.2 * cm, _CONTENT_WIDTH - 4.2 * cm],
    )
    table.setStyle(_grid_style(header_rows=0))
    return table


_EMOTIONAL_LABELS = {"positive": "positivo", "neutral": "neutro", "negative": "negativo"}


def _profile_rows(
    profile: LeadProfileOut | None, styles: dict[str, ParagraphStyle]
) -> list[Flowable]:
    if profile is None or (
        profile.emotional_state is None
        and profile.objective is None
        and profile.level is None
        and profile.availability is None
        and profile.deadline is None
        and profile.decision_maker is None
        and profile.name is None
        and not profile.no_contact
    ):
        return [Paragraph("Sin datos de ficha.", styles["muted"])]
    rows = [
        ("ESTADO EMOCIONAL", _EMOTIONAL_LABELS.get(profile.emotional_state or "", profile.emotional_state or "-")),
        ("OBJETIVO", profile.objective or "-"),
        ("NIVEL", profile.level or "-"),
        ("DISPONIBILIDAD", profile.availability or "-"),
        ("PLAZO", profile.deadline or "-"),
        ("DECISOR", profile.decision_maker or "-"),
        ("NOMBRE", profile.name or "-"),
        ("NO CONTACTAR", "Sí" if profile.no_contact else "No"),
    ]
    table = Table(
        [
            [Paragraph(label, styles["table_label"]), Paragraph(_markup(value), styles["table_body"])]
            for label, value in rows
        ],
        colWidths=[4.6 * cm, _CONTENT_WIDTH - 4.6 * cm],
    )
    table.setStyle(_grid_style(header_rows=0))
    return [table]


def _records_table(payload: ReportPayload, styles: dict[str, ParagraphStyle]) -> Table:
    header = [
        Paragraph(label, styles["table_head"])
        for label in ("FECHA", "TIPO", "DETALLE")
    ]
    rows = [header]
    for record in payload.records:
        kind = _KIND_LABELS.get(record.kind, record.kind.upper())
        detail = f"{record.detail}" + (f" · {record.intent}" if record.intent else "")
        rows.append(
            [
                Paragraph(_markup(record.timestamp or "-"), styles["table_body"]),
                Paragraph(_markup(kind), styles["table_body"]),
                Paragraph(_markup(detail), styles["table_body"]),
            ]
        )
    table = Table(rows, colWidths=[4.6 * cm, 2.6 * cm, _CONTENT_WIDTH - 7.2 * cm])
    table.setStyle(_grid_style())
    return table


def build_conversation_pdf(payload: ReportPayload) -> bytes:
    """Render the full operator report as a branded A4 PDF."""
    buffer = BytesIO()
    doc = _document(buffer, "Informe de conversación — MUSK")
    styles = _report_styles()
    handoff = payload.handoff

    story: list[Flowable] = _header(
        "Informe de conversación", f"Generado: {payload.generated_at}", styles
    )
    story.append(Spacer(1, 0.2 * cm))
    story.append(_meta_table(payload, styles))

    story.append(_section(1, "Transcripción de la conversación", styles))
    if not payload.messages:
        story.append(Paragraph("Sin mensajes.", styles["muted"]))
    else:
        for index, message in enumerate(payload.messages, start=1):
            story.append(_message_bubble(index, message.role, message.text, styles))

    story.append(_section(2, "Ficha del contacto", styles))
    story.extend(_profile_rows(payload.profile, styles))

    story.append(_section(3, "Aviso al equipo comercial", styles))
    if handoff is None:
        story.append(Paragraph("No se ha generado aviso en esta sesión.", styles["muted"]))
    else:
        story.append(_handoff_rows(handoff, styles))

    if payload.qualification_answers:
        story.append(_section(4, "Respuestas de cualificación", styles))
        for answer in payload.qualification_answers:
            story.append(
                Paragraph(
                    f"<b>{_markup(answer.question_id)}:</b> {_markup(answer.answer)}",
                    styles["normal"],
                )
            )

    if handoff is not None and handoff.doubts:
        story.append(_section(5, "Dudas pendientes en el aviso", styles))
        for doubt in handoff.doubts:
            story.append(Paragraph(f"• {_markup(doubt)}", styles["normal"]))

    if handoff is not None and handoff.after_handoff:
        story.append(_section(6, "Mensajes posteriores al aviso", styles))
        for after_message in handoff.after_handoff:
            story.append(Paragraph(f"• {_markup(after_message)}", styles["normal"]))

    story.append(_section(7, "Trazabilidad de eventos", styles))
    if not payload.records:
        story.append(Paragraph("Sin registros.", styles["muted"]))
    else:
        story.append(_records_table(payload, styles))

    story.append(_section(8, "Registro de dudas", styles))
    if not payload.doubts:
        story.append(Paragraph("Sin dudas registradas.", styles["muted"]))
    else:
        for index, doubt in enumerate(payload.doubts, start=1):
            story.append(Paragraph(f"{index}. {_markup(doubt)}", styles["callout"]))

    doc.build(story, onFirstPage=_footer, onLaterPages=_footer)
    return buffer.getvalue()
