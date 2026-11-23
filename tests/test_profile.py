"""Tests for the lead profile (ficha del lead) and the CAL question limit."""

from __future__ import annotations

from app.agent import MuskAgent


def _agent() -> MuskAgent:
    return MuskAgent()


async def test_emotional_state_positive_from_first_response() -> None:
    agent = _agent()
    await agent.run_turn("bien")
    assert agent.profile.emotional_state == "positive"


async def test_emotional_state_negative_from_first_response() -> None:
    agent = _agent()
    await agent.run_turn("fatal")
    assert agent.profile.emotional_state == "negative"


async def test_cal_answer_is_captured_into_the_profile() -> None:
    agent = _agent()
    first_question = agent._next_follow_up()
    assert agent._pending_qualification == "CAL-01"
    assert first_question == "¿Qué te gustaría conseguir con la formación?"
    await agent.run_turn("quiero cambiar de rumbo profesional")
    assert agent.profile.objective == "quiero cambiar de rumbo profesional"
    assert agent.qualification_answers == [("CAL-01", "quiero cambiar de rumbo profesional")]


def test_cal_questions_are_capped_at_four() -> None:
    agent = _agent()
    asked: list[str] = []
    for _ in range(4):
        agent._next_follow_up()
        assert agent._pending_qualification is not None
        asked.append(agent._pending_qualification)
    assert len(set(asked)) == 4
    agent._next_follow_up()
    assert agent._pending_qualification is None


async def test_stop_marks_no_contact_and_blocks_new_messages() -> None:
    agent = _agent()
    result = await agent.run_turn("no me escribas")
    assert result.action == "stop"
    assert agent.profile.no_contact is True
    assert agent.is_stopped
    follow_up = await agent.run_turn("hola")
    assert follow_up.suppressed is True


def test_profile_survives_state_round_trip() -> None:
    agent = _agent()
    agent.profile.objective = "ser developer"
    agent.profile.no_contact = True
    agent._qualification_answers.append(("CAL-01", "ser developer"))

    restored = _agent()
    restored.load_state(agent.export_state())

    assert restored.profile.objective == "ser developer"
    assert restored.profile.no_contact is True
    assert restored.qualification_answers == [("CAL-01", "ser developer")]
