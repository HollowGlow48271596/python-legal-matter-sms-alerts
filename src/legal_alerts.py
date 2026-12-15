"""Domain decisions for matter intake, signing, and deadline follow-up."""

from dataclasses import dataclass
from typing import Any

from .infrai_client import SmsClient


@dataclass(frozen=True)
class Matter:
    matter_id: str
    client_phone: str
    signed_document: bool = False
    days_to_deadline: int | None = None


def alert_for(matter: Matter) -> dict[str, str] | None:
    if matter.signed_document:
        return {"to": matter.client_phone, "body": f"Matter {matter.matter_id}: your signed document is ready."}
    if matter.days_to_deadline is not None and matter.days_to_deadline <= 2:
        return {"to": matter.client_phone, "body": f"Matter {matter.matter_id}: your deadline is in {matter.days_to_deadline} days."}
    return None


def send_matter_alert(matter: Matter, client: SmsClient) -> dict[str, Any] | None:
    alert = alert_for(matter)
    if alert is None:
        return None
    return client.send_batch([alert])
