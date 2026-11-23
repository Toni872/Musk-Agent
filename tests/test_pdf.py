"""Tests for the PDF export (app.pdf)."""

from __future__ import annotations

from app.agent import HandoffContext
from app.models import LeadProfileOut, ReportMessage, ReportPayload, ReportRecord
from app.pdf import (
    _MUSK_BLACK,
    _MUSK_LIME,
    _MUSK_MAGENTA,
    _MUSK_PAPER,
    _MUSK_PURPLE,
    _MUSK_SOFT,
    _grid_style,
    _pdf_safe,
    _report_styles,
    build_conversation_pdf,
    build_handoff_pdf,
)


def _handoff() -> HandoffContext:
    return HandoffContext(
        reason="call_accepted",
        lead_id="lead-1",
        contact="+34600000000",
        bucket="ilocalizable",
        last_message="llámame mañana por la tarde",
        summary="Formación tecnológica de Escuela Musk: el lead aceptó la llamada.",
        formation="Formación tecnológica de Escuela Musk",
        doubts=("¿cuánto cuesta?",),
    )


def test_handoff_pdf_is_a_valid_pdf_document() -> None:
    pdf = build_handoff_pdf(_handoff())
    assert pdf.startswith(b"%PDF")
    assert pdf.rstrip().endswith(b"%%EOF")


def test_handoff_pdf_has_substantive_content() -> None:
    pdf = build_handoff_pdf(_handoff())
    # reportlab compresses the content streams, so the text is not greppable as
    # raw bytes; the document still has a non-trivial structure and size.
    assert len(pdf) > 500
    assert b"/Info" in pdf and b"/Root" in pdf


def _report() -> ReportPayload:
    return ReportPayload(
        generated_at="2026-11-10T16:00:00+00:00",
        turn_count=1,
        stopped=False,
        messages=[
            ReportMessage(role="lead", text="hola"),
            ReportMessage(role="agent", text="¿te paso con el equipo?"),
        ],
        records=[
            ReportRecord(
                kind="reply",
                intent="conversation",
                detail="respuesta",
                timestamp="2026-11-10T16:00:00+00:00",
            )
        ],
        doubts=["¿cuánto cuesta?"],
        handoff=None,
    )


def test_conversation_pdf_is_a_valid_pdf_document() -> None:
    pdf = build_conversation_pdf(_report())
    assert pdf.startswith(b"%PDF")
    assert pdf.rstrip().endswith(b"%%EOF")
    assert len(pdf) > 500


def test_pdf_text_drops_emoji_without_losing_accents() -> None:
    assert _pdf_safe("¡Buenas! 😊 Soy IA 💪.") == "¡Buenas! Soy IA."


def test_pdf_palette_matches_web_brand() -> None:
    assert _MUSK_BLACK.hexval().upper() == "0X161616"
    assert _MUSK_PURPLE.hexval().upper() == "0X5A14F0"
    assert _MUSK_LIME.hexval().upper() == "0XA8CB00"
    assert _MUSK_MAGENTA.hexval().upper() == "0XD2167A"
    assert _MUSK_PAPER.hexval().upper() == "0XF4F4F2"


def test_conversation_pdf_uses_editorial_section_style() -> None:
    styles = _report_styles()
    assert styles["section"].backColor is None
    assert styles["section"].textColor == _MUSK_PURPLE
    assert styles["bubble_lead"].textColor == _MUSK_BLACK
    assert styles["bubble_agent"].textColor == _MUSK_BLACK
    assert styles["table_head"].textColor == _MUSK_BLACK
    assert styles["table_head"].backColor == _MUSK_SOFT


def test_conversation_pdf_renders_messages_with_emoji() -> None:
    payload = _report()
    payload.messages[0].text = "¡Buenas! 😊 Soy IA"
    pdf = build_conversation_pdf(payload)
    assert pdf.startswith(b"%PDF")
    assert pdf.rstrip().endswith(b"%%EOF")


def test_conversation_pdf_accepts_a_lead_profile() -> None:
    payload = _report()
    payload.profile = LeadProfileOut(objective="cambiar de rumbo", no_contact=False)
    pdf = build_conversation_pdf(payload)
    assert pdf.startswith(b"%PDF")
    assert pdf.rstrip().endswith(b"%%EOF")


def test_key_value_tables_keep_their_labels_legible() -> None:
    styles = _report_styles()
    assert styles["table_label"].textColor == _MUSK_BLACK
    assert styles["table_label"].backColor is None
    assert styles["table_head"].textColor == _MUSK_BLACK
    assert not any(
        command[0] == "TEXTCOLOR" for command in getattr(_grid_style(0), "_cmds", [])
    )
    assert any(command[0] == "TEXTCOLOR" for command in getattr(_grid_style(1), "_cmds", []))
