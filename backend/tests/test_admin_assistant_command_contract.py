from pathlib import Path


def test_owner_assistant_exposes_only_allowlisted_read_only_command():
    admin_page = Path(__file__).resolve().parents[2] / "admin.html"
    source = admin_page.read_text(encoding="utf-8")

    assert 'id="assistantCommand"' in source
    assert 'id="sendAssistantCommand"' in source
    assert 'const allowed=["افحص النظام","فحص النظام","افحص حالة النظام","اعمل فحص للنظام","تحقق من النظام"]' in source
    assert 'if(!allowed.includes(command))' in source
    assert 'هذا الأمر غير متاح حالياً' in source
    assert 'await runOwnerDiagnostics()' in source
    assert 'command==="اعرض سجل الأعطال"' in source
    assert 'async function loadAssistantIncidents()' in source
    assert 'request("/admin/assistant/incidents?limit=100")' in source
    assert 'request("/admin/assistant/incidents"' in source
    assert 'تم تنفيذ إجراء: لا' in source
    assert 'موافقة المالك مطلوبة' in source


def test_owner_assistant_command_normalizes_arabic_punctuation_and_whitespace():
    admin_page = Path(__file__).resolve().parents[2] / "admin.html"
    source = admin_page.read_text(encoding="utf-8")

    assert '.replace(/[؟?!.,،]/g,"")' in source
    assert '.replace(/\\s+/g," ")' in source


def test_owner_in_app_notification_center_is_owner_only_and_refreshes_safely():
    admin_page = Path(__file__).resolve().parents[2] / "admin.html"
    source = admin_page.read_text(encoding="utf-8")

    assert 'id="notificationBell"' in source
    assert 'id="notificationCenter"' in source
    assert 'classList.toggle("hidden",role!=="owner")' in source
    assert 'async function loadOwnerNotifications()' in source
    assert 'request("/admin/assistant/incidents?limit=100")' in source
    assert 'window.setInterval(()=>{if(token&&role==="owner"&&!document.hidden)loadOwnerNotifications()},60000)' in source
    assert 'data-notice-status="acknowledged"' in source
    assert 'Telegram والبريد اختياريان بعد إعداد أسرارهما؛ WhatsApp غير موصول حالياً' in source
