from src.legal_alerts import Matter, alert_for


def test_signed_document_alert_wins_over_deadline_follow_up():
    matter = Matter("MAT-1042", "+15550001111", signed_document=True, days_to_deadline=1)

    assert alert_for(matter) == {
        "to": "+15550001111",
        "body": "Matter MAT-1042: your signed document is ready.",
    }
