"""Tests for FormService that verify the template description reaches the filler."""

from datetime import datetime, timezone
from pathlib import Path
from unittest.mock import MagicMock, patch
from uuid import uuid4

from app.models import Template
from app.services.form import FormService


def test_fill_and_persist_passes_template_description_to_filler(tmp_path):
    service = FormService()

    pdf_path = tmp_path / "template.pdf"
    pdf_path.touch()
    relative_pdf_path = "template.pdf"

    template = Template(
        id=1,
        name="Test Template",
        description="Wildfire incident communications plan",
        fields={},
        pdf_path=relative_pdf_path,
    )

    session = MagicMock()
    input_id = uuid4()

    with (
        patch("app.services.form.filler.fill") as fill,
        patch(
            "app.services.form.create_form",
            side_effect=lambda session, submission: submission,
        ),
        patch("app.services.form.paths.PROJECT_ROOT", tmp_path),
    ):
        result = service.fill_and_persist(
            session=session,
            template=template,
            transcript="Wildfire reported near Blackwood Canyon.",
            input_id=input_id,
            model="test-model",
        )

    fill.assert_called_once()
    call_kwargs = fill.call_args.kwargs

    assert call_kwargs["pdf_path"] == str(pdf_path.resolve())
    assert call_kwargs["narrative"] == "Wildfire reported near Blackwood Canyon."
    assert call_kwargs["model"] == "test-model"
    assert call_kwargs["description"] == "Wildfire incident communications plan"
    assert call_kwargs["out_path"].endswith("_filled.pdf")

    assert result.template_id == 1
    assert result.input_id == input_id
    assert result.input_text == "Wildfire reported near Blackwood Canyon."
    assert result.output_pdf_path.endswith("_filled.pdf")


def test_fills_in_the_same_second_do_not_share_an_output_file(tmp_path, db):
    """Two fills of one PDF can run in the same second, and each submission must
    still serve its own narrative."""
    (tmp_path / "template.pdf").touch()
    template = Template(id=1, name="Test Template", fields={}, pdf_path="template.pdf")

    def write_narrative(**kwargs):
        Path(kwargs["out_path"]).write_text(kwargs["narrative"], encoding="utf-8")

    with (
        patch("app.services.form.filler.fill", side_effect=write_narrative),
        patch("app.services.form.paths.PROJECT_ROOT", tmp_path),
        patch("app.services.form.datetime") as clock,
    ):
        clock.now.return_value = datetime(2026, 7, 4, 10, 15, tzinfo=timezone.utc)
        submissions = [
            FormService().fill_and_persist(db, template, narrative, uuid4())
            for narrative in ("Fire on Ridge Road.", "Flood on Mill Lane.")
        ]

    contents = [(tmp_path / s.output_pdf_path).read_text(encoding="utf-8") for s in submissions]
    assert contents == ["Fire on Ridge Road.", "Flood on Mill Lane."]
