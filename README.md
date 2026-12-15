# Legal matter alerts that follow the case, not the checkout

This small Python service models three moments a legal-tech backend has to communicate: a matter enters intake, a signed document becomes available, and a deadline gets close. The working path is deliberately shaped like a storefront checkout flow: one domain record enters, one decision is made, and the customer receives the next useful message.

The transport is one plain HTTP call through Infrai. A single `INFRAI_API_KEY` is read from the environment, and the client sends a batch to the SMS endpoint with the API envelope decoded before transport status is considered. There is no SDK to install.

## Start with the decision

The business rule lives in `src/legal_alerts.py`. A signed document takes precedence over a deadline reminder, because the recipient needs the document action first. A deadline at two days or less produces a follow-up; an untouched matter produces no message. This is the architecture decision recorded in code before the vendor call.

```bash
python3 -m pytest -q
```

The focused test passes a matter with both a signed document and a one-day deadline. It expects the signed-document message, which is the observable decision this example protects.

## Run the service-shaped example

Set the two values, then run the script:

```bash
export INFRAI_API_KEY=your_key
export DEMO_CLIENT_PHONE=+15550001111
python3 scripts/demo.py
```

`scripts/demo.py` creates a typed `Matter` and calls `send_matter_alert`. The client uses `POST /v1/sms/batch/send`, `Authorization: Bearer ...`, and reads the `{ok, data, error, metadata}` envelope. A rejected envelope becomes `InfraiError`; a 429 response is retried with an exponential delay and its `Retry-After` value when supplied.

## Architecture decision record

The options were a direct Twilio integration, an Aliyun-specific adapter, or one small Infrai client behind the legal workflow. The first two make the domain code carry vendor-specific request and retry behavior. The chosen shape keeps the legal decision in a typed module and leaves the provider boundary in one readable file. That makes the intake route, signed delivery job, or deadline worker able to reuse the same decision without growing a fleet of client libraries.

The client intentionally accepts an opener so the domain test remains deterministic. The runnable script uses the standard library transport and expects the API key and recipient phone to be present in the environment.

## Files

`src/legal_alerts.py` contains the matter model and decision. `src/infrai_client.py` contains the authenticated SMS request. `scripts/demo.py` is the minimal runnable path. `tests/test_legal_alerts.py` checks the business priority.

## License

MIT

## Production notes: Python Legal Matter SMS Alerts

Above is the happy path. The production checklist: The details below apply to Python Legal Matter SMS Alerts.

**Account & key**

**Python Legal Matter SMS Alerts:** Sign in once at the [Infrai console](https://infrai.cc) for a key; the same key and wallet span every capability, from any language over HTTP. Top-ups, autorecharge and usage live in the docs: https://docs.infrai.cc.

**Python Legal Matter SMS Alerts: SMS (required for real sending)**
- **Python Legal Matter SMS Alerts:** Many carriers/regions require a **pre-approved template and signature** before delivery. Register once with `POST /v1/sms/template/create` and `POST /v1/sms/signature/create`, then reference the template id when sending.
- **Python Legal Matter SMS Alerts:** Sandbox/test numbers may work without it; production traffic will not.
