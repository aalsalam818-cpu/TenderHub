from pathlib import Path


def test_scheduled_monitor_is_guarded_and_does_not_claim_unconfigured_health():
    workflow = Path(__file__).resolve().parents[2] / ".github" / "workflows" / "monitor-api.yml"
    text = workflow.read_text(encoding="utf-8")

    assert 'cron: "*/15 * * * *"' in text
    assert "workflow_dispatch:" in text
    assert "TENDERHUB_HEALTHCHECK_URL" in text
    assert "NOT CONFIGURED" in text
    assert "No API was contacted" in text
    assert 'parsed.scheme != "https"' in text
    assert 'parsed.path.rstrip("/") != "/ready"' in text
    assert "NoRedirect" in text
    assert "timeout=10" in text
    assert "range(1, 4)" in text
    assert 'payload.get("status") != "ready"' in text
    assert "no automatic repair was attempted" in text
    assert "last_error = type(exc).__name__" in text
    assert "issues: write" in text
    assert "TenderHub API readiness alert" in text
    assert "result=not_configured" in text
    assert "steps.readiness.outputs.result != 'not_configured'" in text
    assert "CHECK_OUTCOME: ${{ steps.readiness.outputs.result }}" in text
    assert "No automatic repair was attempted" in text
    assert 'last_error = f"{type(exc).__name__}: {exc}"' not in text


def test_monitor_does_not_embed_a_production_endpoint_or_notification_secret():
    workflow = Path(__file__).resolve().parents[2] / ".github" / "workflows" / "monitor-api.yml"
    text = workflow.read_text(encoding="utf-8")

    assert "https://github.com/${owner}/${repo}/actions/runs/" in text
    assert "https://example.com" not in text
    assert "TENDERHUB_SMTP_HOST" in text
    assert "TENDERHUB_SMTP_PORT" in text
    assert "TENDERHUB_SMTP_USERNAME" in text
    assert "TENDERHUB_SMTP_PASSWORD" in text
    assert "TENDERHUB_ALERT_EMAIL_TO" in text
    assert "TENDERHUB_ALERT_EMAIL_FROM" in text
    assert "Send email alert when SMTP is configured" in text
    assert "Email alert not configured; no email was sent." in text
    assert "SMTP_SSL" in text
    assert "starttls" in text
    assert "TENDERHUB_MONITORING_WEBHOOK_URL" in text
    assert "TENDERHUB_MONITORING_WEBHOOK_SECRET" in text
    assert "Update owner in-app notification center when configured" in text
    assert '"/internal/monitoring/events"' in text
    assert '"X-Monitoring-Secret": secret' in text
    assert '"readiness_failed" if os.environ["CHECK_OUTCOME"] == "failure" else "readiness_recovered"' in text
    assert "NoRedirect" in text
    assert "TENDERHUB_TELEGRAM_BOT_TOKEN" in text
    assert "TENDERHUB_TELEGRAM_CHAT_ID" in text
    assert "Send Telegram alert when configured" in text
    assert "Send Telegram recovery notice when configured" in text
    assert "Telegram alert not configured; no message was sent." in text
    assert "continue-on-error: true" in text
    assert "bot" + '" + token + "/sendMessage"' in text
    assert "automatic repair" in text
    assert 'id: owner_alert' in text
    assert 'core.setOutput("transition", "failure_started")' in text
    assert 'core.setOutput("transition", "failure_ongoing")' in text
    assert 'core.setOutput("transition", "recovered")' in text
    assert 'core.setOutput("transition", "steady")' in text
    assert "steps.owner_alert.outputs.transition == 'failure_started'" in text
    assert "steps.owner_alert.outputs.transition == 'recovered'" in text
    assert text.index("Determine alert state and update one GitHub issue") < text.index("Send Telegram alert when configured")
    assert text.index("Determine alert state and update one GitHub issue") < text.index("Send email alert when SMTP is configured")
