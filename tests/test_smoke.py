from report_composer import ReportComposer


def test_report_persistence(tmp_path):
    path = tmp_path / "case.json"
    composer = ReportComposer()
    composer.create_report("Case review", "case-001")
    composer.add_findings(["Finding one"])
    composer.save_report(str(path))

    loaded = ReportComposer()
    loaded.load_report(str(path))
    assert loaded.report_sections["metadata"]["case_id"] == "case-001"
    assert loaded.report_sections["findings"]["key_findings"] == ["Finding one"]
    assert "Finding one" in loaded.export_report("markdown")
